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


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} <BUILD_DIR>")
    build_dir = pathlib.Path(sys.argv[1]).resolve()
    patch_soong_env(build_dir)
    patch_black_orange_theme(build_dir)
    patch_partition_safety_and_cust(build_dir)
    patch_mtp_device_info(build_dir)


if __name__ == "__main__":
    main()
