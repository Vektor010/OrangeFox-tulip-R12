<div align="center">

# 🦊 OrangeFox R12.0 · Redmi Note 6 Pro (`tulip`)

**Unofficial OrangeFox `R12.0` (`fox_16.0`) Device Tree & Automated Cloud Builder for Retrofit Dynamic `tulip`**

[![OrangeFox](https://img.shields.io/badge/OrangeFox-R12.0_%7C_fox__16.0-F59E0B?style=flat-square)](https://gitlab.com/OrangeFox/manifest)
[![Device](https://img.shields.io/badge/Device-Redmi_Note_6_Pro_(tulip)-00F0FF?style=flat-square)](#overview)
[![F2FS](https://img.shields.io/badge/Filesystem-F2FS_%2B_EXT4_%2B_Metadata-10B981?style=flat-square)](#fixes)
[![Partition Limit](https://img.shields.io/badge/Recovery_Max-64_MiB_(67%2C108%2C864_B)-8B5CF6?style=flat-square)](#fixes)

[![English](https://img.shields.io/badge/Language-English-00F0FF.svg?style=flat-square)](README.md)
[![Русский](https://img.shields.io/badge/Язык-Русский-8B5CF6.svg?style=flat-square)](README.ru.md)

![Divider](assets/branding/cyber_60fps_divider.svg)

</div>

<a id="toc"></a>
## 📋 Table of Contents

- [What This Project Solves](#overview)
- [Fixes Compared to Legacy R11.1 Trees](#fixes)
- [Safe Flash & Test Guide](#flash-guide)
- [Cloud Build (GitHub Actions)](#cloud-build)
- [About `Error 1` During ROM Flashing](#error1)
- [GitHub Topics](#topics)

---

<a id="overview"></a>
## 🎯 What This Project Solves

Legacy `OrangeFox R11.1` (`fox_12.1`) builds for `tulip` suffered from broken `F2FS` recovery loops on Android 15/16/17, missing `/metadata` (`logdump`) entries, wrong `whyred` (`832 MiB`) `cust` geometry, oversized kernel DTBs, and decryption stalls on modern ROMs.

This repository provides a clean **`OrangeFox R12.0` (`fox_16.0`)** device tree and GitHub Actions cloud pipeline — nothing needs to be downloaded to your PC to compile it.

---

<a id="fixes"></a>
## 🛠️ Fixes Included

| Area | Legacy `tulip` Tree Issue | Fix in This Tree |
| :--- | :--- | :--- |
| **`F2FS` & `/metadata`** | `recovery.fstab` & `twrp.flags` forced `ext4` only; `/metadata` missing | Both `f2fs` (primary) and `ext4` for `/data` and `/cache`, `/metadata` on `/dev/block/by-name/logdump`, `check_f2fs`/`checkpoint_gc`/`f2fs_io`, `OF_UNBIND_SDCARD_F2FS=1`, `OF_WIPE_METADATA_AFTER_DATAFORMAT=1` |
| **Encryption / Password Wall** | Stalls or password loops on A16/A17 FBE | Configurable CI toggle `skip_fbe_decryption` (default `true` via `OF_SKIP_FBE_DECRYPTION=1` for zero password prompts / unencrypted setups, plus `fscrypt v2` ready when set to `false`) |
| **`tulip` `cust` Geometry** | Used `whyred` `872,415,232` B (`832 MiB`) | Exact `tulip` `mmcblk0p63` size **`871,366,656` B** (`BOARD_SUPER_PARTITION_SIZE=6240075776`) |
| **Partition Safety (`twrp.flags`)** | Listed physical `system`/`vendor`/`cust` as `wipeingui` | Logical partitions kept in `recovery.fstab` only; removed dangerous `wipeingui` on `cust`, `persist`, and `modem`; SD/USB-OTG set to `auto` |
| **Device Identity & Notch UI** | Reported `Redmi Note 5 Pro`, height `2160` | Fixed `Redmi Note 6 Pro` identity (`tulip`, `tulip_global`, `twolip`), `1080x2280` notched statusbar (`OF_SCREEN_H=2280`, `OF_STATUS_H=80`) |
| **64 MiB Recovery Limit** | Unmodified DTBs inflated image size | `ci/trim_dtb.py` keeps only `tulip` `E7T` DTBs (`msm-id 345`) and enforces `<= 67,108,864` bytes |

---

<a id="flash-guide"></a>
## ⚡ Safe Flash & Test Guide

> **Always test via `fastboot boot` first** so your existing working recovery is not overwritten until verified.

```bash
fastboot boot recovery.img
```

Once verified on-device, flash permanently:

```bash
fastboot flash recovery recovery.img
fastboot reboot recovery
```

---

<a id="cloud-build"></a>
## ☁️ Cloud Build (GitHub Actions)

1. Open **Actions → Build OrangeFox R12.0 (tulip) → Run workflow**.
2. Choose:
   - **`manifest_branch`**: `fox_16.0` (latest Android 16 OrangeFox R12.0 base; fallback `14.1` or `12.1`)
   - **`skip_fbe_decryption`**: `true` (boot cleanly without encryption prompts / for unencrypted `/data`) or `false` (test experimental `FBE v2` decrypt)
3. Download the compiled `.img` and `.zip` directly from **Releases** (or job Artifacts).

*(Must run in a **public** repository on free GitHub accounts to get `16 GB` RAM and unlimited minutes.)*

---

<a id="error1"></a>
## 📦 About `Error 1` (`Block device cust size is too small`)

`Error 1` happens because `unsparse_super_empty` / `super_dummy.img` inside **`bouquet` ROM ZIPs** requests `whyred`'s `832 MiB` `cust` instead of `tulip`'s `871,366,656` bytes. That metadata lives inside the ROM ZIP, not inside recovery.

Patch any `bouquet` Android 15/16/17 ROM ZIP cleanly in seconds using:
👉 **[Vektor010/bouquet-dynamic-partitions-fix](https://github.com/Vektor010/bouquet-dynamic-partitions-fix)**

---

<a id="topics"></a>
## 🏷️ GitHub Topics

`orangefox` · `orangefox-r12` · `fox-16` · `tulip` · `redmi-note-6-pro` · `sdm636` · `dynamic-partitions` · `f2fs` · `android-recovery` · `github-actions`

---

<div align="center">

![Divider](assets/branding/cyber_60fps_divider.svg)

### 🌐 NexCore PC Ecosystem & Socials · Vektor010

> Follow new releases, optimization tools, configs, and updates:

[![Telegram](https://img.shields.io/badge/Telegram-NexCore_PC_%7C_%40nexcorepc-050814?style=for-the-badge&logo=telegram&logoColor=00F5FF)](https://t.me/nexcorepc/)
[![YouTube](https://img.shields.io/badge/YouTube-%40Skylake159-050814?style=for-the-badge&logo=youtube&logoColor=FF00E5)](https://www.youtube.com/@Skylake159/videos)
[![Steam](https://img.shields.io/badge/Steam-159rus-050814?style=for-the-badge&logo=steam&logoColor=BD00FF)](https://steamcommunity.com/id/159rus/)
[![GitHub](https://img.shields.io/badge/GitHub-Vektor010-050814?style=for-the-badge&logo=github&logoColor=00F0FF)](https://github.com/Vektor010)

<br>

<sub>If this project helped you — drop a ⭐ Star on the repo and join our Telegram community!</sub>

</div>
