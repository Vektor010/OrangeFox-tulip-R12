#!/usr/bin/env python3
"""Apply CI memory-safety, theme, and partition-protection patches to the synced OrangeFox tree."""
import pathlib
import shutil
import sys


def patch_soong_env(build_dir: pathlib.Path) -> None:
    soong_go = build_dir / "build/soong/ui/build/soong.go"
    if not soong_go.is_file():
        print(f"WARN: {soong_go} not found; skipping GOMEMLIMIT patch")
        return

    src = soong_go.read_text(encoding="utf-8")
    if "GOMEMLIMIT" in src:
        print("Already patched: soong.go GOMEMLIMIT")
        return

    anchor = "\tinvocationEnv := make(map[string]string)\n"
    if anchor not in src:
        raise RuntimeError("Anchor not found in build/soong/ui/build/soong.go")

    patch = (
        anchor
        + '\tfor _, k := range []string{"GOMEMLIMIT", "GOGC", "GOMAXPROCS"} {\n'
        + '\t\tif v := os.Getenv(k); v != "" {\n'
        + "\t\t\tinvocationEnv[k] = v\n"
        + "\t\t}\n"
        + "\t}\n"
    )
    soong_go.write_text(src.replace(anchor, patch, 1), encoding="utf-8")
    print("Patched build/soong/ui/build/soong.go with GOMEMLIMIT/GOGC/GOMAXPROCS pass-through")


def patch_black_orange_theme(build_dir: pathlib.Path) -> None:
    themes_dir = build_dir / "bootable/recovery/gui/theme/portrait_hdpi/themes"
    black_xml = themes_dir / "styles/Black.xml"
    style_xml = themes_dir / "style.xml"
    accent_xml = themes_dir / "accent.xml"

    if not black_xml.is_file() or not style_xml.is_file():
        raise RuntimeError(f"Missing theme files under {themes_dir}")

    shutil.copyfile(black_xml, style_xml)
    text = style_xml.read_text(encoding="utf-8")
    if '<variable name="theme_style" value="Black"/>' not in text or '<variable name="background" value="#000000"/>' not in text:
        raise RuntimeError("Failed to verify Black.xml defaults in style.xml")

    if accent_xml.is_file():
        accent_text = accent_xml.read_text(encoding="utf-8")
        if "#ed6f02" not in accent_text.lower():
            raise RuntimeError(f"OrangeFox accent (#ed6f02) not found in {accent_xml}")

    print("Patched default recovery style.xml -> Black.xml (#000000 + #ed6f02 orange accent)")


def patch_partition_safety_and_cust(build_dir: pathlib.Path) -> None:
    part_cpp = build_dir / "bootable/recovery/partition.cpp"
    if not part_cpp.is_file():
        raise RuntimeError(f"Missing {part_cpp}")

    src = part_cpp.read_text(encoding="utf-8")
    if "Is_Protected_Tulip_Partition" in src:
        print("Already patched: partition.cpp critical partition guard")
        return

    helper_anchor = "bool TWPartition::Process_Fstab_Line(const char *fstab_line, bool Display_Error, std::map<string, Flags_Map> *twrp_flags) {\n"
    helper_code = (
        "static bool Is_Protected_Tulip_Partition(const std::string& mp) {\n"
        "\tstatic const char* const kProtected[] = {\n"
        '\t\t"/modem", "/persist", "/persist_image", "/efs1", "/efs2",\n'
        '\t\t"/efsc", "/efsg", "/firmware", "/bluetooth", "/dsp",\n'
        '\t\t"/aboot", "/cmnlib", "/tz", "/rpm", "/keymaster", "/devcfg"\n'
        "\t};\n"
        "\tfor (const char* p : kProtected) {\n"
        "\t\tif (mp == p) return true;\n"
        "\t}\n"
        "\treturn false;\n"
        "}\n\n"
    )
    if helper_anchor not in src:
        raise RuntimeError("Anchor not found in partition.cpp: Process_Fstab_Line")
    src = src.replace(helper_anchor, helper_code + helper_anchor, 1)

    end_anchor = '\tif (Mount_Point == "/persist" && Can_Be_Mounted) {'
    flag_lock = (
        "\tif (Is_Protected_Tulip_Partition(Mount_Point)) {\n"
        "\t\tCan_Be_Wiped = false;\n"
        "\t\tWipe_Available_in_GUI = false;\n"
        "\t\tWipe_During_Factory_Reset = false;\n"
        "\t\tCan_Flash_Img = false;\n"
        "\t}\n\n"
    )
    if end_anchor not in src:
        raise RuntimeError("Anchor not found in partition.cpp: end of Process_Fstab_Line")
    src = src.replace(end_anchor, flag_lock + end_anchor, 1)

    wipe_anchor = (
        "bool TWPartition::Wipe(string New_File_System) {\n"
        "\tbool wiped = false, update_crypt = false, recreate_media = true;\n"
        "\tint check;\n"
        "\n"
        "\tif (!Can_Be_Wiped) {\n"
        '\t\tgui_msg(Msg(msg::kError, "cannot_wipe=Partition {1} cannot be wiped.")(Display_Name));\n'
        "\t\treturn false;\n"
        "\t}\n"
    )
    wipe_replacement = (
        "bool TWPartition::Wipe(string New_File_System) {\n"
        "\tbool wiped = false, update_crypt = false, recreate_media = true;\n"
        "\tint check;\n"
        "\n"
        "\tif (Is_Protected_Tulip_Partition(Mount_Point) || !Can_Be_Wiped) {\n"
        '\t\tLOGERR("Blocked wipe attempt on protected partition: %s\\n", Mount_Point.c_str());\n'
        '\t\tgui_msg(Msg(msg::kError, "cannot_wipe=Partition {1} cannot be wiped.")(Display_Name));\n'
        "\t\treturn false;\n"
        "\t}\n"
    )
    if wipe_anchor not in src:
        raise RuntimeError("Anchor not found in partition.cpp: TWPartition::Wipe")
    src = src.replace(wipe_anchor, wipe_replacement, 1)

    cust_anchor = '\t\tif (Mount_Point == "/storage")'
    cust_unmap = (
        '\t\tif (Mount_Point == "/cust") {\n'
        '\t\t\tLOGINFO("Unmapping active dynamic partitions before formatting /cust\\n");\n'
        "\t\t\tPartitionManager.Unmap_Super_Devices();\n"
        "\t\t\tFind_Real_Block_Device(Primary_Block_Device, true);\n"
        "\t\t\tFind_Actual_Block_Device();\n"
        "\t\t}\n"
    )
    if cust_anchor not in src:
        raise RuntimeError("Anchor not found in partition.cpp: Wipe /storage check")
    src = src.replace(cust_anchor, cust_unmap + cust_anchor, 1)

    repair_anchor = "bool TWPartition::Repair() {\n\tstring command;\n"
    repair_guard = (
        "bool TWPartition::Repair() {\n\tstring command;\n\n"
        "\tif (Is_Protected_Tulip_Partition(Mount_Point)) {\n"
        '\t\tLOGERR("Blocked repair attempt on protected partition: %s\\n", Mount_Point.c_str());\n'
        '\t\tgui_msg(Msg(msg::kError, "unable_repair=Unable to repair {1}.")(Display_Name));\n'
        "\t\treturn false;\n"
        "\t}\n"
    )
    if repair_anchor not in src:
        raise RuntimeError("Anchor not found in partition.cpp: TWPartition::Repair")
    src = src.replace(repair_anchor, repair_guard, 1)

    resize_anchor = "bool TWPartition::Resize() {\n\tstring command;\n"
    resize_guard = (
        "bool TWPartition::Resize() {\n\tstring command;\n\n"
        "\tif (Is_Protected_Tulip_Partition(Mount_Point)) {\n"
        '\t\tLOGERR("Blocked resize attempt on protected partition: %s\\n", Mount_Point.c_str());\n'
        '\t\tgui_msg(Msg(msg::kError, "cannot_resize=Cannot resize {1}.")(Display_Name));\n'
        "\t\treturn false;\n"
        "\t}\n"
    )
    if resize_anchor not in src:
        raise RuntimeError("Anchor not found in partition.cpp: TWPartition::Resize")
    src = src.replace(resize_anchor, resize_guard, 1)

    part_cpp.write_text(src, encoding="utf-8")
    print("Patched bootable/recovery/partition.cpp with critical partition protection & /cust DM unmap")


def patch_mtp_device_info(build_dir: pathlib.Path) -> None:
    mtp_cpp = build_dir / "bootable/recovery/mtp/ffs/mtp_MtpServer.cpp"
    if not mtp_cpp.is_file():
        raise RuntimeError(f"Missing {mtp_cpp}")

    src = mtp_cpp.read_text(encoding="utf-8")
    old_mfg = 'property_get("ro.build.product", property, "unknown manufacturer");'
    new_mfg = 'property_get("ro.product.manufacturer", property, "Xiaomi");'
    old_mdl = 'property_get("ro.product.model", property, "unknown model");'
    new_mdl = 'property_get("ro.product.model", property, "Redmi Note 6 Pro");'

    if old_mfg not in src:
        if new_mfg in src:
            print("Already patched: mtp_MtpServer.cpp manufacturer/model")
            return
        raise RuntimeError("Anchor not found in mtp_MtpServer.cpp: ro.build.product")

    src = src.replace(old_mfg, new_mfg, 1).replace(old_mdl, new_mdl, 1)
    mtp_cpp.write_text(src, encoding="utf-8")
    print("Patched bootable/recovery/mtp/ffs/mtp_MtpServer.cpp (Manufacturer=Xiaomi, Model=Redmi Note 6 Pro)")


def patch_maintainer_avatar_and_credits(build_dir: pathlib.Path) -> None:
    avatar_src = build_dir / "device/xiaomi/tulip/assets/branding/maintainer.png"
    # Note: rsync in workflow excludes 'assets', so CI also checks device_tree path directly
    ci_avatar_src = build_dir.parent / "device_tree/assets/branding/maintainer.png"
    src_file = avatar_src if avatar_src.is_file() else ci_avatar_src
    if not src_file.is_file():
        raise RuntimeError(f"Missing maintainer avatar PNG ({avatar_src} or {ci_avatar_src})")

    avatar_dst = build_dir / "bootable/recovery/gui/theme/portrait_hdpi/images/Default/About/maintainer.png"
    if not avatar_dst.parent.is_dir():
        raise RuntimeError(f"Missing About image dir: {avatar_dst.parent}")
    shutil.copyfile(src_file, avatar_dst)
    print(f"Installed maintainer avatar {src_file.name} -> {avatar_dst}")

    credits_candidates = [
        p
        for root in (build_dir / "bootable/recovery", build_dir / "vendor/recovery")
        if root.is_dir()
        for p in root.rglob("credits.txt")
        if p.is_file()
    ]
    if not credits_candidates:
        print("Warning: credits.txt not found under bootable/recovery or vendor/recovery")
    for credits_txt in credits_candidates:
        orig = credits_txt.read_text(encoding="utf-8", errors="ignore")
        marker = "ORANGEFOX RECOVERY R12.0  [TULIP]"
        if marker not in orig:
            header = (
                "======================================\n"
                "  ORANGEFOX RECOVERY R12.0 [TULIP]\n"
                "  Xiaomi Redmi Note 6 Pro (SDM636)\n"
                "======================================\n\n"
                "[ MAINTAINER & REPOSITORY ]\n"
                "  Maintainer : Skylake159\n"
                "  GitHub     : github.com/Vektor010\n"
                "  Project    : OrangeFox-tulip-R12\n"
                "  Channel    : t.me/nexcorepc\n\n"
                "[ BUILD HIGHLIGHTS ]\n"
                "  * A17 Kernel 4.19.325 (E7T DTB)\n"
                "  * FBEv2 Decryption (A17 + legacy)\n"
                "  * Dynamic Partitions & fastbootd\n"
                "  * Safe /cust, /modem & /persist\n\n"
                "======================================\n\n"
            )
            credits_txt.write_text(header + orig, encoding="utf-8")
            print(f"Prepended Skylake159 maintainer info to {credits_txt}")

    theme_dir = build_dir / "bootable/recovery/gui/theme/portrait_hdpi"
    images_xml = theme_dir / "resources/images.xml"
    styles_xml = theme_dir / "resources/styles.xml"
    settings_xml = theme_dir / "pages/settings.xml"

    if images_xml.is_file() and styles_xml.is_file() and settings_xml.is_file():
        img_src = images_xml.read_text(encoding="utf-8")
        fixed_tag = '<font name="fixed" filename="FiraCode-Regular.ttf" size="29"/>'
        credits_font_tag = '<font name="credits_font" filename="FiraCode-Regular.ttf" size="34"/>'
        if credits_font_tag not in img_src:
            if fixed_tag not in img_src:
                raise RuntimeError(f"Expected fixed font definition not found in {images_xml}")
            images_xml.write_text(
                img_src.replace(fixed_tag, f"{fixed_tag}\n\t\t{credits_font_tag}", 1),
                encoding="utf-8",
            )
            print(f"Added credits_font (size=34) to {images_xml}")

        sty_src = styles_xml.read_text(encoding="utf-8")
        textbox_block = (
            '\t\t<style name="textbox">\n'
            '\t\t\t<background color="%background%"/>\n'
            '\t\t\t<font resource="fixed" spacing="1" color="%text%"/>\n'
            '\t\t</style>'
        )
        credits_style_block = (
            '\t\t<style name="credits_box">\n'
            '\t\t\t<background color="%background%"/>\n'
            '\t\t\t<font resource="credits_font" spacing="2" color="%text%"/>\n'
            '\t\t</style>'
        )
        if 'name="credits_box"' not in sty_src:
            if textbox_block not in sty_src:
                raise RuntimeError(f"Expected textbox style block not found in {styles_xml}")
            styles_xml.write_text(
                sty_src.replace(textbox_block, f"{textbox_block}\n\n{credits_style_block}", 1),
                encoding="utf-8",
            )
            print(f"Added credits_box style to {styles_xml}")

        set_src = settings_xml.read_text(encoding="utf-8")
        credits_old = (
            '\t\t\t<listbox style="textbox">\n'
            '\t\t\t\t<condition var1="credits_page" var2="0"/>\n'
            '\t\t\t\t<placement x="24" y="%tab_title_h%" w="1032" h="%credits_listbox_h%"/>\n'
            '\t\t\t\t<read filename="/twres/credits.txt"/>\n'
            '\t\t\t</listbox>'
        )
        credits_new = credits_old.replace('<listbox style="textbox">', '<listbox style="credits_box">', 1)
        if '<listbox style="credits_box">' not in set_src:
            if credits_old not in set_src:
                raise RuntimeError(f"Expected about_credits listbox block not found in {settings_xml}")
            settings_xml.write_text(set_src.replace(credits_old, credits_new, 1), encoding="utf-8")
            print(f"Switched credits.txt listbox to credits_box in {settings_xml}")
    else:
        print("Warning: theme XML files missing; skipped credits_font upgrade")


def patch_lockscreen_swipe_and_gestures(build_dir: pathlib.Path) -> None:
    theme_dir = build_dir / "bootable/recovery/gui/theme/portrait_hdpi"
    navbar_xml = theme_dir / "themes/navbar.xml"
    vars_xml = theme_dir / "resources/vars.xml"
    anywhere_xml = theme_dir / "pages/anywhere.xml"

    if not navbar_xml.is_file() or not vars_xml.is_file() or not anywhere_xml.is_file():
        raise RuntimeError(f"Missing theme lockscreen XML files under {theme_dir}")

    # Show the visible "Swipe to unlock" slider by default instead of hidden 48px gesture zone
    nav_src = navbar_xml.read_text(encoding="utf-8")
    nav_new = (
        '<?xml version="1.0"?>\n'
        "<recovery>\n"
        "\t<variables>\n"
        '\t\t<variable name="navbar_disable" value="0"/>\n'
        '\t\t<variable name="navbar_disable_add" value="0"/>\n'
        '\t\t<variable name="screen_h" value="%screen_original_h%"/>\n'
        '\t\t<variable name="real_gestures_enable" value="0"/>\n'
        "\t</variables>\n"
        "</recovery>\n"
    )
    navbar_xml.write_text(nav_new, encoding="utf-8")
    print("Patched navbar.xml default (real_gestures_enable=0, classic visible Swipe-to-Unlock slider enabled)")

    # Also enlarge bottom unlock gesture hitbox & lower swipe threshold in case user enables gesture mode later
    vars_src = vars_xml.read_text(encoding="utf-8")
    old_var = '<variable name="unlock_gest_y" value="%screen_original_h%-48"/>'
    new_var = '<variable name="unlock_gest_y" value="%screen_original_h%-240"/>'
    if old_var not in vars_src:
        raise RuntimeError("Anchor not found in vars.xml: unlock_gest_y")
    vars_xml.write_text(vars_src.replace(old_var, new_var, 1), encoding="utf-8")

    any_src = anywhere_xml.read_text(encoding="utf-8")
    old_gest = '<placement x="0" y="%unlock_gest_y%" w="%screen_w%" h="144"/>\n\t\t\t\t<fill color="#00000000"/>\n\t\t\t\t<settings side="0" sense="300" />'
    new_gest = '<placement x="0" y="%unlock_gest_y%" w="%screen_w%" h="240"/>\n\t\t\t\t<fill color="#00000000"/>\n\t\t\t\t<settings side="0" sense="160" />'
    if old_gest not in any_src:
        # Handle CRLF if present
        old_gest_crlf = old_gest.replace("\n", "\r\n")
        new_gest_crlf = new_gest.replace("\n", "\r\n")
        if old_gest_crlf not in any_src:
            raise RuntimeError("Anchor not found in anywhere.xml: unlock_gest_y gesture")
        any_src = any_src.replace(old_gest_crlf, new_gest_crlf, 1)
    else:
        any_src = any_src.replace(old_gest, new_gest, 1)
    anywhere_xml.write_text(any_src, encoding="utf-8")
    print("Patched vars.xml & anywhere.xml (unlock_gest_y=-240, h=240, sense=160)")


def patch_fbe_decryption_tulip(build_dir: pathlib.Path) -> None:
    """Port tulip FBEv2 decryption patches (mapper prepdecrypt, DE key reload, SQLite snapshot) to fox_16.0."""
    # 1. device/qcom/twrp-common/crypto/system/bin/prepdecrypt.sh
    prep = build_dir / "device/qcom/twrp-common/crypto/system/bin/prepdecrypt.sh"
    if not prep.is_file():
        raise RuntimeError(f"Missing {prep}")
    psrc = prep.read_text(encoding="utf-8")
    if "prepdecrypt.use_mapper" not in psrc:
        old_boot_chk = '\tcheck_fastboot_boot\n'
        new_boot_chk = (
            '\tcheck_fastboot_boot\n\n'
            '\t# Align Keymaster runtime props with recovery.img header (17.0.0 / 2026-12-01, 0x220001ac)\n'
            '\tosver="17"\n'
            '\tpatchlevel="2026-12-01"\n'
            '\t$setprop_bin "ro.build.version.release" "$osver"\n'
            '\tsed -i "s/ro.build.version.release=.*/ro.build.version.release=$osver/g" "/$DEFAULTPROP"\n'
            '\t$setprop_bin "ro.build.version.security_patch" "$patchlevel"\n'
            '\tsed -i "s/ro.build.version.security_patch=.*/ro.build.version.security_patch=$patchlevel/g" "/$DEFAULTPROP"\n'
        )
        old_sys = '\t\tTEMPSYS=/s\n\t\tsyspath="/dev/block/bootdevice/by-name/system$suffix"'
        new_sys = (
            "\t\tTEMPSYS=/s\n"
            "\t\tpartition_dir=/dev/block/bootdevice/by-name\n"
            '\t\tif [ "$(getprop prepdecrypt.use_mapper)" = "true" ] && [ -e "/dev/block/mapper/system$suffix" ] && [ -e "/dev/block/mapper/vendor$suffix" ]; then\n'
            "\t\t\tpartition_dir=/dev/block/mapper\n"
            "\t\tfi\n"
            '\t\tsyspath="$partition_dir/system$suffix"'
        )
        old_ven = '\t\t\tTEMPVEN=/v\n\t\t\tvenpath="/dev/block/bootdevice/by-name/vendor$suffix"'
        new_ven = '\t\t\tTEMPVEN=/v\n\t\t\tvenpath="$partition_dir/vendor$suffix"'
        old_bug = 'if ! [ "$venpatchlevel" = "venpatchlevel_device" ]; then'
        new_bug = 'if ! [ "$venpatchlevel" = "$venpatchlevel_device" ]; then'
        old_osv = (
            '\t\t\t\tlog_print 2 "Current OS Version: $osver"\n'
            '\t\t\t\tosver=$(grep -i -m 1 \'ro.build.version.release=\' "$TEMPSYS/$BUILDPROP"  | cut -f2 -d\'=\' -s)'
        )
        new_osv = (
            '\t\t\t\tlog_print 2 "Current OS Version: $osver"\n'
            '\t\t\t\tosver_cur="$osver"\n'
            '\t\t\t\tosver=$(grep -i -m 1 \'ro.build.version.release=\' "$TEMPSYS/$BUILDPROP"  | cut -f2 -d\'=\' -s)\n'
            '\t\t\t\tif [ -n "$osver" ] && [ -n "$osver_cur" ] && [ "${osver%%.*}" -ne "${osver_cur%%.*}" ] 2>/dev/null; then\n'
            '\t\t\t\t\tlog_print 2 "Keeping recovery OS Version ($osver_cur != $osver) to match recovery header for Keymaster compatibility."\n'
            '\t\t\t\t\tosver="$osver_cur"\n'
            '\t\t\t\tfi'
        )
        old_pl = (
            '\t\t\t\tlog_print 2 "Current Security Patch Level: $patchlevel"\n'
            '\t\t\t\tpatchlevel=$(grep -i -m 1 \'ro.build.version.security_patch=\' "$TEMPSYS/$BUILDPROP"  | cut -f2 -d\'=\' -s)'
        )
        new_pl = (
            '\t\t\t\tlog_print 2 "Current Security Patch Level: $patchlevel"\n'
            '\t\t\t\tpatchlevel_cur="$patchlevel"\n'
            '\t\t\t\tpatchlevel=$(grep -i -m 1 \'ro.build.version.security_patch=\' "$TEMPSYS/$BUILDPROP"  | cut -f2 -d\'=\' -s)\n'
            '\t\t\t\tif [ -n "$patchlevel" ] && [ -n "$patchlevel_cur" ]; then\n'
            '\t\t\t\t\tpl_rom_num=$(echo "$patchlevel" | sed \'s/-//g\')\n'
            '\t\t\t\t\tpl_cur_num=$(echo "$patchlevel_cur" | sed \'s/-//g\')\n'
            '\t\t\t\t\tif [ "$pl_rom_num" -ne "$pl_cur_num" ] 2>/dev/null; then\n'
            '\t\t\t\t\t\tlog_print 2 "Keeping recovery Security Patch Level ($patchlevel_cur != $patchlevel) to match recovery header for Keymaster compatibility."\n'
            '\t\t\t\t\t\tpatchlevel="$patchlevel_cur"\n'
            '\t\t\t\t\tfi\n'
            '\t\t\t\tfi'
        )
        for a in (old_boot_chk, old_sys, old_ven, old_bug, old_osv, old_pl):
            if a not in psrc:
                raise RuntimeError(f"Anchor not found in prepdecrypt.sh: {a!r}")
        psrc = (
            psrc.replace(old_boot_chk, new_boot_chk, 1)
            .replace(old_sys, new_sys, 1)
            .replace(old_ven, new_ven, 1)
            .replace(old_bug, new_bug, 1)
            .replace(old_osv, new_osv, 1)
            .replace(old_pl, new_pl, 1)
        )
        prep.write_text(psrc, encoding="utf-8")
        print("Patched device/qcom/twrp-common/.../prepdecrypt.sh (use_mapper + 17/2026-12-01 lock)")

    # 2. bootable/recovery/twrp.cpp (skip premature copySqliteDb before DE keys are reloaded)
    twrp_cpp = build_dir / "bootable/recovery/twrp.cpp"
    if not twrp_cpp.is_file():
        raise RuntimeError(f"Missing {twrp_cpp}")
    tsrc = twrp_cpp.read_text(encoding="utf-8")
    if "android::keystore::copySqliteDb();" in tsrc:
        tsrc = tsrc.replace('#include "FsCrypt.h"\n#include "Decrypt.h"\n', '#include "FsCrypt.h"\n', 1)
        old_blk = "#ifdef TW_INCLUDE_CRYPTO\n\tandroid::keystore::copySqliteDb();\n#endif\n\tDecrypt_Page(skip_decryption, datamedia);"
        if old_blk not in tsrc:
            raise RuntimeError("Anchor not found in twrp.cpp: copySqliteDb before Decrypt_Page")
        tsrc = tsrc.replace(old_blk, "\tDecrypt_Page(skip_decryption, datamedia);", 1)
        twrp_cpp.write_text(tsrc, encoding="utf-8")
        print("Patched bootable/recovery/twrp.cpp (removed early copySqliteDb before Decrypt_Page)")

    # 3. system/vold/FsCrypt.h & FsCrypt.cpp (expose fscrypt_reload_de_keys via fox_16.0 restoreCachedKeys)
    fsc_h = build_dir / "system/vold/FsCrypt.h"
    fsc_c = build_dir / "system/vold/FsCrypt.cpp"
    if not fsc_h.is_file() or not fsc_c.is_file():
        raise RuntimeError("Missing system/vold/FsCrypt.{h,cpp}")
    fhs = fsc_h.read_text(encoding="utf-8")
    if "fscrypt_reload_de_keys" not in fhs:
        anchor_fh = "bool fscrypt_init_user0();\n"
        if anchor_fh not in fhs:
            raise RuntimeError("Anchor not found in FsCrypt.h: fscrypt_init_user0")
        fsc_h.write_text(fhs.replace(anchor_fh, anchor_fh + "bool fscrypt_reload_de_keys();\n", 1), encoding="utf-8")
    fcs = fsc_c.read_text(encoding="utf-8")
    if "fscrypt_reload_de_keys" not in fcs:
        anchor_fc = "bool fscrypt_init_user0() {"
        if anchor_fc not in fcs:
            raise RuntimeError("Anchor not found in FsCrypt.cpp: fscrypt_init_user0")
        reload_fn = (
            "bool fscrypt_reload_de_keys() {\n"
            "    return android::vold::restoreCachedKeys(DATA_MNT_POINT);\n"
            "}\n\n"
        )
        fsc_c.write_text(fcs.replace(anchor_fc, reload_fn + anchor_fc, 1), encoding="utf-8")
        print("Patched system/vold/FsCrypt.{h,cpp} (fscrypt_reload_de_keys)")

    # 4. system/vold/KeystoreInfo.hpp & KeystoreInfo.cpp (safe sqlite3_backup snapshot helper)
    kh = build_dir / "system/vold/KeystoreInfo.hpp"
    kc = build_dir / "system/vold/KeystoreInfo.cpp"
    if not kh.is_file() or not kc.is_file():
        raise RuntimeError("Missing system/vold/KeystoreInfo.{hpp,cpp}")
    khs = kh.read_text(encoding="utf-8")
    if "backupDatabase" not in khs:
        anchor_kh = "public:\n"
        if anchor_kh not in khs:
            raise RuntimeError("Anchor not found in KeystoreInfo.hpp: public:")
        kh.write_text(khs.replace(anchor_kh, anchor_kh + "static bool backupDatabase(const char* source, const char* destination);\n", 1), encoding="utf-8")
    kcs = kc.read_text(encoding="utf-8")
    if "KeystoreInfo::backupDatabase" not in kcs:
        inc_anchor = '#include "KeystoreInfo.hpp"\n'
        fn_anchor = "std::string KeystoreInfo::uint2hex(int64_t num) {"
        if inc_anchor not in kcs or fn_anchor not in kcs:
            raise RuntimeError("Anchor not found in KeystoreInfo.cpp")
        backup_fn = (
            "\nbool KeystoreInfo::backupDatabase(const char* source, const char* destination) {\n"
            "\tusing Database = std::unique_ptr<sqlite3, decltype(&sqlite3_close)>;\n"
            "\tsqlite3* db = nullptr;\n"
            "\tint rc = sqlite3_open_v2(source, &db, SQLITE_OPEN_READONLY, nullptr);\n"
            "\tDatabase src(db, sqlite3_close);\n"
            "\tif (rc != SQLITE_OK) {\n"
            '\t\tfprintf(stderr, "Unable to open ROM Keystore database (%d)\\n", rc);\n'
            "\t\treturn false;\n"
            "\t}\n"
            "\tdb = nullptr;\n"
            "\trc = sqlite3_open_v2(destination, &db, SQLITE_OPEN_READWRITE, nullptr);\n"
            "\tDatabase dst(db, sqlite3_close);\n"
            "\tif (rc != SQLITE_OK) {\n"
            '\t\tfprintf(stderr, "Unable to open recovery Keystore snapshot (%d)\\n", rc);\n'
            "\t\treturn false;\n"
            "\t}\n"
            '\tsqlite3_backup* copy = sqlite3_backup_init(dst.get(), "main", src.get(), "main");\n'
            "\tif (!copy) {\n"
            '\t\tfprintf(stderr, "Unable to start Keystore snapshot: %s\\n", sqlite3_errmsg(dst.get()));\n'
            "\t\treturn false;\n"
            "\t}\n"
            "\trc = sqlite3_backup_step(copy, -1);\n"
            "\tconst int finish = sqlite3_backup_finish(copy);\n"
            "\tif (rc != SQLITE_DONE || finish != SQLITE_OK) {\n"
            '\t\tfprintf(stderr, "Unable to complete Keystore snapshot (%d, %d)\\n", rc, finish);\n'
            "\t\treturn false;\n"
            "\t}\n"
            "\treturn true;\n"
            "}\n\n"
        )
        kcs = kcs.replace(inc_anchor, "#include <memory>\n" + inc_anchor, 1).replace(fn_anchor, backup_fn + fn_anchor, 1)
        kc.write_text(kcs, encoding="utf-8")
        print("Patched system/vold/KeystoreInfo.{hpp,cpp} (sqlite3_backup snapshot)")

    # 5. system/vold/Decrypt.h & Decrypt.cpp (reload DE keys + prepareKeystoreDatabase)
    dh = build_dir / "system/vold/Decrypt.h"
    dc = build_dir / "system/vold/Decrypt.cpp"
    if not dh.is_file() or not dc.is_file():
        raise RuntimeError("Missing system/vold/Decrypt.{h,cpp}")
    dhs = dh.read_text(encoding="utf-8")
    if "void copySqliteDb();" in dhs:
        dh.write_text(dhs.replace("    void copySqliteDb();\n", "", 1), encoding="utf-8")
    dcs = dc.read_text(encoding="utf-8")
    if "prepareKeystoreDatabase" not in dcs:
        old_copy = (
            "\tvoid copySqliteDb() {\n"
            '\t\tstd::string keystore_path = "/tmp/misc/keystore/";\n'
            '\t\tstd::string dst = keystore_path + "persistent.sqlite";\n'
            '\t\tstd::string src = "/data/misc/keystore/persistent.sqlite";\n'
            "\t\tstd::ifstream srcif(src.c_str(), std::ios::binary);\n"
            "\t\tstd::ofstream dstof(dst.c_str(), std::ios::binary);\n"
            "\t\tprintf(\"copying '%s' to '%s'\\n\", src.c_str(), dst.c_str());\n"
            "\t\tdstof << srcif.rdbuf();\n"
            "\t\tsrcif.close();\n"
            "\t\tdstof.close();\n"
            "\t}"
        )
        new_prep = (
            "\tstatic bool prepareKeystoreDatabase() {\n"
            "\t\tstatic std::mutex mutex;\n"
            "\t\tstatic bool prepared = false;\n"
            "\t\tstd::lock_guard<std::mutex> lock(mutex);\n"
            "\t\tif (prepared) return true;\n\n"
            '\t\tconstexpr char directory[] = "/tmp/misc/keystore";\n'
            '\t\tconstexpr char source[] = "/data/misc/keystore/persistent.sqlite";\n'
            '\t\tconstexpr char destination[] = "/tmp/misc/keystore/persistent.sqlite";\n'
            "\t\tTemporaryFile snapshot(directory);\n"
            "\t\tif (snapshot.fd == -1) {\n"
            '\t\t\tperror("Failed to create temporary Keystore database");\n'
            "\t\t\treturn false;\n"
            "\t\t}\n"
            "\t\tif (!KeystoreInfo::backupDatabase(source, snapshot.path)) return false;\n"
            "\t\tif (rename(snapshot.path, destination) != 0) {\n"
            '\t\t\tperror("Failed to install recovery Keystore database");\n'
            "\t\t\treturn false;\n"
            "\t\t}\n"
            "\t\tprepared = true;\n"
            '\t\tputs("Prepared recovery Keystore database");\n'
            "\t\treturn true;\n"
            "\t}"
        )
        synth_anchor = 'bool Decrypt_User_Synth_Pass(const userid_t user_id, const std::string& Password) {\n\tprintf("Attempting to decrypt user\'s synthetic password\\n");\n'
        synth_new = synth_anchor + "\tif (!android::keystore::prepareKeystoreDatabase()) return false;\n"
        early_copy = "\t\tandroid::keystore::copySqliteDb(); // early copy db for keystore\n"
        du_anchor = '    std::string filename;\n    bool Default_Password = (Password == "!");\n'
        du_new = du_anchor + "\tif (!fscrypt_reload_de_keys()) return false;\n"
        for a in ("#include <fstream>\n", old_copy, synth_anchor, early_copy, du_anchor):
            if a not in dcs:
                raise RuntimeError(f"Anchor not found in Decrypt.cpp: {a!r}")
        dcs = (
            dcs.replace("#include <fstream>\n", "#include <mutex>\n", 1)
            .replace(old_copy, new_prep, 1)
            .replace(synth_anchor, synth_new, 1)
            .replace(early_copy, "", 1)
            .replace(du_anchor, du_new, 1)
        )
        dc.write_text(dcs, encoding="utf-8")
        print("Patched system/vold/Decrypt.{h,cpp} (snapshot prepareKeystoreDatabase + fscrypt_reload_de_keys)")


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} <BUILD_DIR>")
    build_dir = pathlib.Path(sys.argv[1]).resolve()
    patch_soong_env(build_dir)
    patch_black_orange_theme(build_dir)
    patch_partition_safety_and_cust(build_dir)
    patch_mtp_device_info(build_dir)
    patch_maintainer_avatar_and_credits(build_dir)
    patch_lockscreen_swipe_and_gestures(build_dir)
    patch_fbe_decryption_tulip(build_dir)


if __name__ == "__main__":
    main()
