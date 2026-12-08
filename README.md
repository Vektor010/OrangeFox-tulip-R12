<div align="center">

<a href="https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17">
  <img src="assets/branding/hero_orangefox_r12.jpg" width="820" alt="OrangeFox R12 · Redmi Note 6 Pro (tulip) · Android 17"/>
</a>

# 🦊 OrangeFox R12.0 · Redmi Note 6 Pro (`tulip`)

**Unofficial OrangeFox `R12.0` (`fox_16.0`) Device Tree, A17 Kernel Integration & Cloud CI Builder for Retrofit Dynamic `tulip`**

[![Author](https://img.shields.io/badge/Maintainer-Skylake159_(Vektor010)-F59E0B?style=flat-square&logo=github&logoColor=FFFFFF)](https://github.com/Vektor010)
[![Repo](https://img.shields.io/badge/Repository-Vektor010%2FOrangeFox--tulip--R12-00F0FF?style=flat-square&logo=github&logoColor=00F0FF)](https://github.com/Vektor010/OrangeFox-tulip-R12)
[![Releases](https://img.shields.io/badge/Releases-Download_IMG_%26_ZIP-10B981?style=flat-square&logo=github&logoColor=FFFFFF)](https://github.com/Vektor010/OrangeFox-tulip-R12/releases)
[![Actions](https://img.shields.io/badge/CI-GitHub_Actions_%2B_ccache-8B5CF6?style=flat-square&logo=githubactions&logoColor=FFFFFF)](https://github.com/Vektor010/OrangeFox-tulip-R12/actions)
[![Kernel](https://img.shields.io/badge/Kernel-A17_4.19.325_SouthWest--NG-00F0FF?style=flat-square&logo=linux&logoColor=FFFFFF)](#kernel-a17)

[![English](https://img.shields.io/badge/Language-English-00F0FF.svg?style=flat-square)](README.md)
[![Русский](https://img.shields.io/badge/Язык-Русский-8B5CF6.svg?style=flat-square)](README.ru.md)

![Divider](assets/branding/cyber_60fps_divider.svg)

</div>

<a id="toc"></a>
## 📋 Table of Contents

- [Maintainer & Official Links](#author)
- [A17 Kernel & Hardware Audit](#kernel-a17)
- [Fixes Included in This Build](#fixes)
- [Partition Safety & Formatting](#partitions)
- [Safe Flash & Test Guide](#flash-guide)
- [Cloud Build & Persistent Cache (GitHub Actions)](#cloud-build)
- [Related `Vektor010` Projects & `Error 1` Fix](#error1)
- [GitHub Topics](#topics)

---

<a id="author"></a>
## 👤 Maintainer & Official Links

- **Maintainer & Builder (`OF_MAINTAINER`):** **`Skylake159`** ([`Vektor010`](https://github.com/Vektor010))
- **Source Repository:** [`github.com/Vektor010/OrangeFox-tulip-R12`](https://github.com/Vektor010/OrangeFox-tulip-R12)
- **Precompiled Releases (`.img` / `.zip` / `SHA256SUMS.txt`):** [`OrangeFox-tulip-R12/releases`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases)
- **Cloud Build Logs & Artifacts:** [`OrangeFox-tulip-R12/actions`](https://github.com/Vektor010/OrangeFox-tulip-R12/actions)
- **Creator Links:** [Telegram (`@skylake159`)](https://t.me/skylake159) · [Telegram Channel (`@nexcorepc`)](https://t.me/nexcorepc) · [GitHub (`Vektor010`)](https://github.com/Vektor010)

---

<a id="kernel-a17"></a>
## ⚙️ A17 Kernel & Hardware Audit

- **Active Kernel:** Android 17 `Linux 4.19.325-cip136-st20-SouthWest-NG-0.23.0` (bundled at [`prebuilt/Image.gz-dtb`](prebuilt/Image.gz-dtb), `19,428,196` bytes, trimmed to the single `tulip` `SDM 636 PM660 + PM660L MTP E7T` DTB via [`ci/trim_dtb.py`](ci/trim_dtb.py)).
- **CI Integrity Checks:** Both staging and post-build `Validate size` steps verify exact kernel SHA-256, `4.19.325-cip136-st20-SouthWest-NG-0.23.0` version string, single `E7T` DTB inside the final `recovery.img`, command line `< 512` bytes, and compressed ramdisk within `tulip` bootloader limits.
- **Verified Drivers & Subsystems:** `NVTCapacitiveTouchScreen` (`NVT-ts`, `msmgpio 67`, `1080x2280`), `mdss_dsi_nt36672a_e7t_shenchao_fhdplus_video`, `QPNP SMB2` + `FG Gen3` (`power_supply/battery`, `bms`, `usb`), `qti-haptics`, `dwc3` USB FunctionFS (`ffs.adb`, `ffs.mtp`, `ffs.fastboot`), `F2FS` + `EXT4` + Device Mapper (`dm-0`..`dm-4`).

---

<a id="fixes"></a>
## 🛠️ Fixes Included in This Build

| Component | Previous Issue | Fix Implemented |
| :--- | :--- | :--- |
| **Author, Avatar & Theme** | Default `Cream` white theme (`#F9F1E7`), placeholder About circle | `OF_MAINTAINER := Skylake159`; [`ci/apply_ci_patches.py`](ci/apply_ci_patches.py) sets `styles/Black.xml` (`#000000` + `#ed6f02`), circular `Skylake159` avatar (`About/maintainer.png`), and updated `/twres/credits.txt` |
| **Lockscreen Unlock** | `real_gestures_enable=1` hid slider with tiny 48px gesture zone | Defaulted `real_gestures_enable=0` & `navbar_disable=0` for classic visible Swipe-to-Unlock, plus enlarged fallback gesture hitbox (`240px`, `sense=160`) |
| **Touchscreen (`NVT-ts`) & Wake** | Boot blanking conflict (`TW_SCREEN_BLANK_ON_BOOT` + un-paired `TW_NO_SCREEN_BLANK`) | Removed `TW_SCREEN_BLANK_ON_BOOT`, paired `TW_NO_SCREEN_BLANK := true` with `FOX_NO_BLANK_DT2W := 1` (dims backlight without suspending DSI/touch) |
| **Battery Reading (`0%`)** | Missing `android.hardware.health@2.1` HAL caused `0%` battery and 1s `hwservicemanager` spam | Enabled `TW_USE_LEGACY_BATTERY_SERVICES := true`, `OF_USE_LEGACY_BATTERY_SERVICES := 1`, and `TW_CUSTOM_BATTERY_PATH := "/sys/class/power_supply/battery"` |
| **MTP & Device Name (`Windows`)** | `mtp.gs0` failed with `EBUSY`; `mtp_MtpServer.cpp` sent `ro.build.product` (`tulip`) + cached `Note 5 Pro` VID/PID (`05C6:9039`) | Added `ffs.mtp` FunctionFS gadget (`18D1:4EE2`) in [`recovery/root/init.recovery.usb.rc`](recovery/root/init.recovery.usb.rc) and patched `mtp_MtpServer.cpp` to report `Xiaomi` / `Redmi Note 6 Pro` |
| **Dynamic Partitions (`super`)** | AOSP 16 defaulted `AB_OTA_UPDATER := true`, breaking `/system_root`, `/vendor`, `/product`, `/system_ext`, `/odm` | Forced `AB_OTA_UPDATER := false` in [`device.mk`](device.mk), removing `update_engine_sideload` / `boot@1.x` bloat and mapping all 5 logical partitions cleanly |
| **Crash Loops & Size Budget** | Incompatible `vendor.qti.hardware.vibrator.service` exited every 5s; ramdisk exceeded bootloader limit | Stripped incompatible vibrator service + unused fonts/tools (`TW_EXTRA_LANGUAGES := false` keeps `en`/`ru` while dropping `4.94 MB` `wqy-microhei.ttf`, `FOX_ENABLE_APP_MANAGER := 0`) |

---

<a id="partitions"></a>
## 🔒 Partition Safety & Formatting

- **`/cust` (`mmcblk0p63`):** Visible and selectable in the standard Wipe checkbox list (`twrp.flags`). Because Android 17 dynamic partitions (`system_ext` `dm-4`) map extents inside `cust`, [`ci/apply_ci_patches.py`](ci/apply_ci_patches.py) patches `TWPartition::Wipe` to safely call `PartitionManager.Unmap_Super_Devices()` before formatting `/cust`.
- **Critical Protection (`modem`, `persist`, `efs`):** `persist`, `persist_image`, `firmware`, `modem`, `bluetooth`, `dsp`, `efs1`, `efs2`, `efsc`, `efsg`, and bootloader partitions (`aboot`, `cmnlib`, `tz`, `rpm`, `keymaster`, `devcfg`) are excluded from Wipe/Format/Flash UI (`canbewiped=0`) **and** hard-locked in `partition.cpp` (`Process_Fstab_Line`, `Wipe`, `Repair`, `Resize`) while keeping **Backup & Restore** active (`backup=1`).

---

<a id="flash-guide"></a>
## ⚡ Safe Flash & Test Guide

> **Always test via `fastboot boot` first** so your existing recovery is untouched until verified.

```bash
fastboot boot recovery.img
```

*(Note on `tulip` bootloader: if running `fastboot boot` twice in a row, reboot bootloader once via `fastboot reboot bootloader` before the second boot.)*

Permanent flash once verified:

```bash
fastboot flash recovery recovery.img
fastboot reboot recovery
```

---

<a id="cloud-build"></a>
## ☁️ Cloud Build & Persistent Cache (GitHub Actions)

1. Open **[Actions → Build OrangeFox R12.0 (tulip) → Run workflow](https://github.com/Vektor010/OrangeFox-tulip-R12/actions/workflows/build_ofox.yml)**.
2. Choose `manifest_branch` (`fox_16.0`), `build_type` (`Unofficial`/`Beta`), and `skip_fbe_decryption` (`true` by default for A17 compatibility).
3. Workflow uses **persistent `ccache` (`-M 6G`, `compression=true`, `CCACHE_COMPILERCHECK=content`)** and **`GOCACHE`** with unique rolling `github.run_id` primary keys + `restore-keys` prefixes and post-save pruning within GitHub's `10 GiB` limit.
4. Outputs (`.img`, `.zip`, `SHA256SUMS.txt`, `MD5SUMS.txt`, `build.log`, `ccache_stats.txt`) are published to **[GitHub Actions Artifacts](https://github.com/Vektor010/OrangeFox-tulip-R12/actions)** and **[GitHub Releases](https://github.com/Vektor010/OrangeFox-tulip-R12/releases)**.

---

<a id="error1"></a>
## 📦 Related `Vektor010` Projects & `Error 1` Fix

`Error 1: Block device cust size is too small` during `bouquet` ROM ZIP installs is caused by `whyred`'s `832 MiB` `cust` header inside the ROM ZIP metadata instead of `tulip`'s `871,366,656` bytes.

- 👉 **[Vektor010/OrangeFox-tulip-R12](https://github.com/Vektor010/OrangeFox-tulip-R12)** — Main repository (`Skylake159` / `Vektor010`)
- 👉 **[Vektor010/bouquet-dynamic-partitions-fix](https://github.com/Vektor010/bouquet-dynamic-partitions-fix)** — Fix `Error 1` in Android 15/16/17 `bouquet` ROM ZIPs
- 👉 **[Vektor010 Profile](https://github.com/Vektor010)** — All optimization tools, kernel projects & utilities by `Vektor010` / `Skylake159`

---

<a id="topics"></a>
## 🏷️ GitHub Topics

`orangefox` · `orangefox-r12` · `fox-16` · `tulip` · `redmi-note-6-pro` · `sdm636` · `dynamic-partitions` · `f2fs` · `android-17` · `skylake159` · `android-recovery` · `github-actions`

---

<div align="center">

![Divider](assets/branding/cyber_60fps_divider.svg)

### 🌐 NexCore PC Ecosystem & Socials · Skylake159 (`Vektor010`)

> Follow new releases, optimization tools, configs, and updates:

[![GitHub Repo](https://img.shields.io/badge/Repo-OrangeFox--tulip--R12-050814?style=for-the-badge&logo=github&logoColor=00F0FF)](https://github.com/Vektor010/OrangeFox-tulip-R12)
[![GitHub Profile](https://img.shields.io/badge/GitHub-Vektor010-050814?style=for-the-badge&logo=github&logoColor=8B5CF6)](https://github.com/Vektor010)
[![Telegram Personal](https://img.shields.io/badge/Telegram-%40skylake159-050814?style=for-the-badge&logo=telegram&logoColor=00F5FF)](https://t.me/skylake159)
[![Telegram Channel](https://img.shields.io/badge/Telegram-%40nexcorepc-050814?style=for-the-badge&logo=telegram&logoColor=10B981)](https://t.me/nexcorepc)

<br>

<sub>If this project helped you — drop a ⭐ Star on <a href="https://github.com/Vektor010/OrangeFox-tulip-R12">Vektor010/OrangeFox-tulip-R12</a> and follow <a href="https://github.com/Vektor010">Skylake159 (`Vektor010`)</a>!</sub>

</div>
