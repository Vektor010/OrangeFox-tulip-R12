<div align="center">

# 🛠️ OrangeFox R12.0 (`tulip`) · Technical Architecture & Hardware Audit

[![English](https://img.shields.io/badge/Language-English-0F766E.svg?style=flat-square)](TECHNICAL.md)
[![Русский](https://img.shields.io/badge/Язык-Русский-6D28D9.svg?style=flat-square)](TECHNICAL.ru.md)
[![Back to README](https://img.shields.io/badge/Back-README-10B981?style=flat-square)](../README.md)

![Divider](../assets/branding/cyber_60fps_divider.svg)

</div>

> This document holds low-level hardware measurements, ELF/crypto engineering details, partition protection hooks, and CI internals moved out of [`README.md`](../README.md) to keep the main page beginner-friendly.

---

## 1. A17 Kernel & Hardware Subsystem Audit

- **Bundled Kernel:** `Linux 4.19.325-cip136-st20-SouthWest-NG-0.23.0` (`prebuilt/Image.gz-dtb`, `19,428,196` bytes, `GPL-2.0-only`). Source tree: `sundrams-playground/android_kernel_xiaomi_sdm660_southwest-ng` (`bouquet` @ `53e100cb852422ab6d555e83b6b2d7f1b6276448`, atop `pix106` `0.23.0`), built with AOSP Clang `22.0.2` (`r596125`) and `sdm660_defconfig + whyred.config + tulip.config` (see [`KERNEL_SOURCE.md`](KERNEL_SOURCE.md) & [`prebuilt/Image.gz-dtb.ikconfig`](../prebuilt/Image.gz-dtb.ikconfig); byte-for-byte reproducibility is not tested).
- **Single-DTB Trimming (`ci/trim_dtb.py`):** Strips multi-DTB entries down to the single `tulip` `SDM 636 PM660 + PM660L MTP E7T` DTB; CI verifies exact SHA-256, version string, single `E7T` DTB inside `recovery.img`, `cmdline < 512` bytes, and compressed ramdisk `<= 34,603,008` bytes (`33 MiB`).
- **Verified Drivers & HALs:**
  - Display & Touch: `mdss_dsi_nt36672a_e7t_shenchao_fhdplus_video` (`1080x2280`, `440 dpi`) + `NVTCapacitiveTouchScreen` (`NVT-ts`, `msmgpio 67`) with `TW_NO_SCREEN_BLANK := true` and `FOX_NO_BLANK_DT2W := 1`.
  - Power / Battery: `QPNP SMB2` + `FG Gen3` via `TW_USE_LEGACY_BATTERY_SERVICES := true` and `/sys/class/power_supply/battery` (fixes `0%` battery reading without `health@2.1` spam).
  - USB FunctionFS (`init.recovery.usb.rc`): `ffs.adb`, `ffs.mtp` (`18D1:4EE2`), `ffs.fastboot` (`18D1:4EE0`), plus `mtp_MtpServer.cpp` patch reporting `Xiaomi` / `Redmi Note 6 Pro`.
  - Storage & DM: `F2FS`, `EXT4`, `qti_dynamic_partitions` (`dm-0`..`dm-4`), `AB_OTA_UPDATER := false`.

---

## 2. FBEv2 Decryption Root-Cause Engineering

<div align="center">

![FBEv2 Pipeline](../assets/branding/fbev2_chain_en.svg)

</div>

Five chained failures in `fox_16.0` on `SDM636` had to be resolved for cold-boot decryption:

1. **Broken `fox_12.1` crypto blobs replaced:** Older `tedomi2705` blobs linked nonexistent `/sbin/linker64` and `libclang_rt.ubsan_standalone-aarch64-android.so`, mismatched `libpuresoftkeymasterdevice.so`, and pointed to `/vendor/firmware_mnt/image/keymaster.mdt`. Replaced with byte-verified QTI `qseecomd`, `android.hardware.keymaster@3.0-service`, and `android.hardware.gatekeeper@1.0-service` binaries matching live `tulip` `/vendor`, standard `/system/bin/linker64`, and `/dev/binderfs`.
2. **Boot timing race fixed:** Removed premature `start qseecomd/keymaster/gatekeeper` in `init.recovery.qcom.rc` so `init.recovery.qcom_decrypt.rc` triggers them after `prepdecrypt` sets `crypto.ready=1`.
3. **Keymaster `-38` / `-62` Alignment Across Android 16 & 17:** Qualcomm `aboot` passes the loaded `recovery.img` header's `OS_VERSION` + `OS_PATCH_LEVEL` to QSEE TA, while Keymaster 3.0 rejects both mismatched `configure()` properties (`-38`) and newer-keyblob downgrades (`-62` -> `-38`). Starting in **Build 19**, `BoardConfig.mk` sets `--os_version 17.0.0 --os_patch_level 2026-12` (`0x220001ac`), `PLATFORM_SECURITY_PATCH := 2026-12-01`, and `ci/apply_ci_patches.py` locks `prepdecrypt.sh` to `17 / 2026-12-01` (with `use_mapper` `/dev/block/mapper/*`), matching live Android 17 `InfinityX 4.3` keyblobs cleanly.
4. **Splash-screen freeze fixed via framework VINTF:** `fox_16.0` omitted `/system/etc/vintf/manifest.xml` (`android.hidl.manager@1.2::IServiceManager/default`), causing `hwservicemanager` to set `hwservicemanager.disabled=true` and stall crypto HALs. Bundling `manifest.xml` (`3,402` B) and `compatibility_matrix.xml` (`71,968` B) resolved this cleanly.
5. **Android 16/17 `vold` Keystore2 DB + `33 MiB` Ramdisk Budget:** Integrated `KeystoreInfo::backupDatabase` (`sqlite3_backup` snapshot) and `fscrypt_reload_de_keys`, removed premature `copySqliteDb` in `twrp.cpp`, and audited ELF `.so` dependencies to prune 17 unreferenced vendor libraries (`6,951,488` B uncompressed saved, `0` missing symbols).

**Verified Live Metrics (`Build 17` on Android 16 `InfinityX 3.12` & `Build 19` on Android 17 `InfinityX 4.3`):**
- `Build 19` (`Android 17`, no screen lock): `ro.build.version.release=17`, `ro.build.version.security_patch=2026-12-01`, `twrp.decrypt.done=true`, `twrp.all.users.decrypted=true`, `keystore.crash_count=0`, `init.svc.keymaster-3-0=running`, readable `/sdcard` & `/sdcard/Fox`, `mmcblk0` scheduler `[mq-deadline]` (`read_ahead_kb=512`, `iostats=0`).
- `Build 17` (`Android 16`, no lock + password lock): `ro.orangefox.variant=F2FS-FBEv2`, interactive password prompt verified, `0` `^E:` lines in `/tmp/recovery.log`, `sys.usb.config=mtp,adb`.
- **Untested:** Android 17 PIN/password screen lock on Build 19, and encrypted Android 12–15/16 ROMs specifically on Build 19's `17.0.0 / 2026-12-01` header.
- **Credits (`FBEv2` & Kernel Upstream):** Special thanks to [`xyz-sundram`](https://github.com/xyz-sundram) ([`@sundramsg`](https://t.me/sundramsg) · [`sundrams-playground`](https://github.com/sundrams-playground)) for sharing the `bouquet` trees, `FBEv2` / `Keystore2` decryption patches, and the `SouthWest-NG 4.19.325` kernel (`pix106` base).

---

## 3. Retrofit Dynamic Partitions, `lptools` & `fastbootd` Audit

### Hardware Layout Example (`6357460b`, `InfinityX 3.12` Android 16, 64 GB)

*(Exact logical allocations depend on the currently installed ROM and storage variant; not universal.)*

| Device Node | Observed Size | Notes |
| :--- | :--- | :--- |
| `/dev/block/bootdevice/by-name/system` | `5,220,859,904` B (`~4.86 GiB`) | Physical super pool primary device |
| `/dev/block/bootdevice/by-name/vendor` | `2,147,483,648` B (`2.0 GiB`) | Retrofitted pool member |
| `/dev/block/bootdevice/by-name/cust` | `871,366,656` B (`~831 MiB`) | Retrofitted pool member (`mmcblk0p63`) |
| `/dev/block/mapper/system` | `1,425,793,024` B (`~1.33 GiB`) | Allocated by `InfinityX`; target of `/system_image` in `twrp.flags` |
| `/dev/block/mapper/system_ext` | `1,018,413,056` B (`~971 MiB`) | Dynamic logical partition |
| `/dev/block/mapper/product` | `626,683,904` B (`~598 MiB`) | Contains `app/`, `priv-app/`, `framework/`, `overlay/`, `lib/`, `lib64/` |
| `/dev/block/mapper/vendor` | `712,097,792` B (`~679 MiB`) | Target of `/vendor_image` in `twrp.flags` |
| `/dev/block/mapper/odm` | `233,472` B (`228 KiB`) | Dynamic logical partition |
| `/system/bin/lptools free` | `2,453,708,800` B (`~2.28 GiB`) | Unallocated free space in `qti_dynamic_partitions` |

### `fastbootd`, Bootloader & `lptools` Behavior Verified on Device

- **`lptools` (`/system/bin/lptools`, `110,968` B):**
  - `Usage: /system/bin/lptools <create|remove|resize|replace|map|unmap|free|unlimited-group|clear-cow>`
  - `Usage: /system/bin/lptools resize <partition name> <newsize>`
  - Live `resize` + GSI flash via `Install Image` was **not executed** during audit.
- **`fastbootd` (`TW_INCLUDE_FASTBOOTD := true`, `/system/bin/fastbootd` `2,123,392` B):**
  - `twrp reboot fastboot` (GUI `Menu → Reboot → Fastboot`) enters userspace `fastbootd` cleanly (`USB\VID_18D1&PID_4EE0`, `Class_FF&SubClass_42&Prot_03`).
  - `adb reboot fastboot` did **not** enter `fastbootd` on `tulip`.
  - Older Xiaomi Windows drivers (`android_winusb.inf`, `11/03/2016`) do not include `PID_4EE0` and show `DEVPKEY_Device_ProblemCode: 28` until manually assigned `Android Bootloader Interface` in Device Manager.
  - Hardware `aboot` bootloader returns `OKAY` on `fastboot reboot recovery` but **boots into Android OS instead of recovery**.

---

## 4. Partition Guards & Cloud CI Architecture

- **`partition.cpp` Protections (`ci/apply_ci_patches.py`):**
  - `Is_Protected_Tulip_Partition` hard-blocks `Wipe`, `Repair`, `Resize`, and UI flashing (`canbewiped=0`, `Can_Flash_Img = false`) on `/modem`, `/persist`, `/persist_image`, `/efs1`, `/efs2`, `/efsc`, `/efsg`, `/firmware`, `/bluetooth`, `/dsp`, `/aboot`, `/cmnlib`, `/tz`, `/rpm`, `/keymaster`, `/devcfg` while keeping `backup=1`.
  - `TWPartition::Wipe` calls `PartitionManager.Unmap_Super_Devices()` safely before formatting `/cust`.
- **GitHub Actions CI (`.github/workflows/build_ofox.yml`):**
  - Persistent `ccache` (`-M 6G`, `compression=true`, `CCACHE_COMPILERCHECK=content`) and `GOCACHE` with rolling `github.run_id` primary keys, `restore-keys` fallbacks, and safe cache pruning within `10 GiB`.
  - `ci/apply_ci_patches.py` applies Black (`#000000`) + Orange (`#ed6f02`) theme, visible lockscreen swipe (`real_gestures_enable=0`), circular `maintainer.png` avatar, compact `credits.txt`, `credits_font` (`34px` `credits_box`), and `prepdecrypt` / `vold` patches.
