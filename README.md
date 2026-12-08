<div align="center">

<a href="https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17">
  <img src="assets/branding/hero_orangefox_r12.jpg" width="820" alt="OrangeFox R12 · Redmi Note 6 Pro (tulip) · Android 17 + FBEv2 Decryption"/>
</a>

# 🔓 OrangeFox R12.0 (tulip) · FBEv2 Decryption WORKS! (Verified on Android 17)

**TWRP / OrangeFox Recovery for Xiaomi Redmi Note 6 Pro (`tulip`) · Auto `/data` Decryption (`FBEv2`) · A17 4.19.325 Kernel · Dynamic Partitions & GSI (`fastbootd`)**

[![FBEv2](https://img.shields.io/badge/FBEv2_Decryption-VERIFIED_(Android_17)-10B981?style=flat-square&logo=shield&logoColor=FFFFFF)](#decryption)
[![Release](https://img.shields.io/badge/Unofficial_Release-R12.0--A17-00F0FF?style=flat-square&logo=github&logoColor=FFFFFF)](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17)
[![Maintainer](https://img.shields.io/badge/Maintainer-Skylake159-F59E0B?style=flat-square&logo=github&logoColor=FFFFFF)](https://github.com/Vektor010)
[![Actions](https://img.shields.io/badge/CI-GitHub_Actions_%2B_ccache-8B5CF6?style=flat-square&logo=githubactions&logoColor=FFFFFF)](https://github.com/Vektor010/OrangeFox-tulip-R12/actions)
[![Donate](https://img.shields.io/badge/Donate-DonationAlerts-FF6B00?style=flat-square&logo=ko-fi&logoColor=FFFFFF)](https://www.donationalerts.com/r/nexcorepc)

[![English](https://img.shields.io/badge/Language-English-00F0FF.svg?style=flat-square)](README.md)
[![Русский](https://img.shields.io/badge/Язык-Русский-8B5CF6.svg?style=flat-square)](README.ru.md)

![Divider](assets/branding/cyber_60fps_divider.svg)

</div>

> **Download Always Updated at the Canonical Release URL:**
> **[`https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17)**

<a id="toc"></a>
## 📋 Table of Contents

- [FBEv2 Decryption Works (Verified Status)](#decryption)
- [How We Cracked & Fixed Decryption](#how-decryption-fixed)
- [GSI Installation Guide (OrangeFox TWRP & `fastbootd`)](#gsi-guide)
- [Safe Recovery Flash & Test Guide](#flash-guide)
- [A17 Kernel & Hardware Audit](#kernel-a17)
- [Fixes Included in This Build](#fixes)
- [Partition Safety & Formatting](#partitions)
- [Note for Redmi Note 5 Pro (`whyred`) & `bouquet` Users](#whyred)
- [Cloud Build & Persistent Cache](#cloud-build)
- [Maintainer, Support & Related Projects](#author)
- [GitHub Topics](#topics)

---

<a id="decryption"></a>
## 🔓 FBEv2 Decryption Works! (Hardware-Verified Status)

**Full automatic `/data` & `/data/media/0` FBEv2 decryption is now LIVE and verified on real Xiaomi Redmi Note 6 Pro (`tulip`) hardware running encrypted Android 17!**

- **`twrp.decrypt.done=true` & `twrp.all.users.decrypted=true`** out of the box on cold boot — zero manual commands required.
- **Settings persistence unlocked:** OrangeFox settings, backups, logs, and `/sdcard/Fox` save cleanly on encrypted ROMs, and MTP (`Xiaomi / Redmi Note 6 Pro`) exposes internal storage directly to Windows/Linux.
- **Zero errors in `recovery.log`:** all five core security daemons (`hwservicemanager`, `keystore2`, `qseecomd`, `android.hardware.keymaster@3.0-service`, `android.hardware.gatekeeper@1.0-service`) launch in sequence with `0` `E:` lines logged at cold boot.

| Encryption Scenario | Verification Status | Notes |
| :--- | :--- | :--- |
| **Android 17 (`InfinityX`, SDK 36) default encryption** | 🟢 **VERIFIED** | Hardware-tested on `tulip` (`aes-256-xts` / `aes-256-cts:v2`, cold boot from flash & RAM, `/data/media/0` unlocked) |
| **Screen-lock PIN / Pattern / Password (`synthetic password`)** | ⚪ **NOT TESTED YET** | `KeystoreInfo::backupDatabase` (`sqlite3_backup` snapshot) & `fscrypt_reload_de_keys` patches are compiled in, awaiting live PIN/pattern confirmation |
| **Android 12 / 13 / 14 / 15 / 16 encrypted ROMs** | ⚪ **NOT TESTED YET** | Uses the same QTI `keymaster@3.0` + `FBEv2` + no-downgrade `prepdecrypt.sh` stack, not yet verified on A12–A16 hardware boots |

<div align="center">

![FBEv2 Decryption Pipeline](assets/branding/fbev2_chain_en.svg)

</div>

---

<a id="how-decryption-fixed"></a>
## 🧠 How We Cracked & Fixed Decryption

Getting **FBEv2 decryption** working inside **`fox_16.0` (Android 16/17 recovery base)** on `SDM636` (`tulip`) required fixing five chained failures that silently broke earlier builds:

| # | Root Cause Discovered | Engineering Fix Implemented |
| :--- | :--- | :--- |
| **1** | **Broken `fox_12.1` crypto blobs** hardcoded `/sbin/linker64`, depended on missing `ubsan` libs, mismatched `libpuresoftkeymasterdevice.so` symbols, and read a nonexistent `/vendor/firmware_mnt/image/keymaster.mdt` | Replaced with byte-verified QTI `qseecomd`, `keymaster@3.0`, and `gatekeeper@1.0` blobs matching live `tulip` `/vendor`, standard `/system/bin/linker64`, and `/dev/binderfs` |
| **2** | **QSEE Keymaster `-38` (`Configure failed`)** whenever a ROM carried an older SPL (`2026-09-01`) than recovery's `PLATFORM_SECURITY_PATCH` (`2026-11-01`) | Added **no-downgrade guards** in `prepdecrypt.sh` so recovery preserves its higher SPL (`2026-11-01 > ROM SPL`) and OS level while mounting `/dev/block/mapper/*` |
| **3** | **Splash-screen freeze due to missing framework VINTF manifest:** `hwservicemanager` checked `/system/etc/vintf/manifest.xml`, got `-2`, disabled itself (`hwservicemanager.disabled=true`), and froze HAL startup | Bundled framework `/system/etc/vintf/manifest.xml` (`android.hidl.manager@1.2::IServiceManager/default`) and `compatibility_matrix.xml` directly in [`recovery/root/system/etc/vintf`](recovery/root/system/etc/vintf) |
| **4** | **Service start race condition + Android 16/17 `vold` DB timing:** manual service starts raced `prepdecrypt`, and early `copySqliteDb` failed against locked WAL Keystore2 DBs | Removed premature service starts in `init.recovery.qcom.rc` (letting `crypto.ready=1` trigger them cleanly) and integrated `KeystoreInfo::backupDatabase` (`sqlite3_backup` snapshot) + `fscrypt_reload_de_keys` |
| **5** | **`tulip` bootloader `33 MiB` compressed ramdisk limit overflow** (`34.9 MiB > 33.0 MiB`) after adding modern crypto stack | Audited ELF dynamic dependencies strictly against `/system/lib64` + `/vendor/lib64` and pruned 17 unreferenced vendor libraries (`6.95 MB` uncompressed saved, `0` missing symbols) |

---

<a id="gsi-guide"></a>
## 🚀 GSI Installation Guide (OrangeFox TWRP & `fastbootd`)

### Dynamic Partition Layout & Reality Check on `tulip`

`tulip` uses **retrofitted `qti_dynamic_partitions`** pooled across physical `system`, `vendor`, and `cust` (`871,366,656` bytes) in [`BoardConfig.mk`](BoardConfig.mk) and [`recovery.fstab`](recovery.fstab).

- **Logical `system` size is NOT fixed:** every installed dynamic ROM resizes `/dev/block/mapper/system` to fit its own build and leaves the remaining pool free in `qti_dynamic_partitions`.
- **Example observed on hardware (`InfinityX` A17, 64 GB device — varies by ROM and is NOT universal):**
  - Physical partitions: `by-name/system = 5,220,859,904` B (`~4.86 GiB`), `vendor = 2,147,483,648` B (`2.0 GiB`), `cust = 871,366,656` B (`~831 MiB`)
  - Allocated logical partitions: `system = 1,425,793,024` B (`~1.33 GiB`), `system_ext = ~971 MiB`, `product = 626,683,904` B (`~598 MiB`), `vendor = ~679 MiB`, `odm = 228 KiB`
  - Unallocated free space reported by `/system/bin/lptools free`: **`2,453,708,800` B (`~2.28 GiB`)**

### Which Flashing Method Should You Choose?

| Method | Requirement | Best For | Current Audit Status |
| :--- | :--- | :--- | :--- |
| **Method 1: OrangeFox `Install Image`** | No PC needed | GSI `.img` fitting inside your current logical `system` (e.g. `<= 1.33 GiB` on the example layout) | 🟢 **Target Verified:** `/system_image` maps safely to `/dev/block/mapper/system` in [`twrp.flags`](recovery/root/system/etc/twrp.flags) without overwriting `super` metadata |
| **Method 2: Built-in `fastbootd`** | PC + USB cable | Large GSIs (`1.5 – 3.5 GB+`) that require dynamically expanding `system` | 🟡 **Partial Audit:** `TW_INCLUDE_FASTBOOTD := true` & `Menu → Reboot → Fastboot` (`VID_18D1&PID_4EE0`) verified on hardware; Windows requires `Android Bootloader Interface` driver assignment (`ProblemCode 28` on old 2016 Xiaomi drivers); live `fastboot flash system` / delete **not yet hardware-tested** |

> ⚠️ **CRITICAL SAFETY RULES BEFORE FLASHING ANY GSI:**
> - **Back up first:** Use **Backup** on `Boot`, `Persist`, `Modem`, and `EFS` before modifying system partitions. `Persist`, `Modem`, `EFS`, and bootloader partitions are locked against wiping in `twrp.flags` & `partition.cpp` — never force-erase them.
> - **Do NOT wipe `/cust` unnecessarily:** Active dynamic partitions (`system_ext`, etc.) map extents onto `cust`. Leave `Cust` unchecked during normal GSI flashes.
> - **`Format Data` erases ALL personal data:** Performing **Wipe → Format Data (`yes`)** permanently destroys all internal storage files (`/sdcard`), photos, downloads, apps, and encryption keys.

---

### Method 1: OrangeFox `Install Image` (No PC)

Use this method when your uncompressed GSI `.img` fits inside your current `/dev/block/mapper/system` capacity:

1. Copy the extracted raw `.img` file (if archived as `.img.xz`, extract it first) onto MicroSD or internal storage.
2. In OrangeFox, open **Files / Install → Install Image**.
3. Select the GSI `.img` file → choose **`System Image`** (`/dev/block/mapper/system`) → **Swipe to Flash**.
4. *(Only when switching ROM bases or instructed by your GSI)*: open **Wipe → Format Data** and type `yes` *(⚠️ **destroys all user data in `/data` and `/sdcard`**)*.
5. Tap **Reboot → System**.

<details>
<summary>🧪 Experimental / Advanced: Expanding <code>system</code> via Built-in <code>lptools</code> (Not Live-Tested on GSI)</summary>

> ⚠️ **Experimental Notice:** The `/system/bin/lptools` binary usage syntax below is directly verified in this recovery (`Usage: /system/bin/lptools resize <partition name> <newsize>`), **but live resizing + flashing a `> 1.33 GiB` GSI in TWRP has NOT been hardware-tested yet**. Do not resize blindly without checking free pool space first.

1. Check available pool bytes in OrangeFox **Terminal**:

```bash
lptools free
```

2. Only if `Free space` covers your needed expansion *(example below expands to `3.5 GiB` = `3758096384` bytes; unmap/remount cleanly or reboot recovery afterward before flashing `System Image`)*:

```bash
lptools resize system 3758096384
```

</details>

---

### Method 2: Built-in `fastbootd` (Via PC — For Large `1.5 – 3.5 GB+` GSIs)

`TW_INCLUDE_FASTBOOTD := true` is enabled in [`BoardConfig.mk`](BoardConfig.mk), bundling `/system/bin/fastbootd`.

1. **Enter `fastbootd` from OrangeFox:** tap **Menu → Reboot → Fastboot** (or `adb shell twrp reboot fastboot`).
   - *Verified behavior on `tulip`:* `Menu → Reboot → Fastboot` boots userspace `fastbootd` cleanly (`USB\VID_18D1&PID_4EE0`). **`adb reboot fastboot` does NOT enter `fastbootd` on `tulip` bootloader — always use the OrangeFox UI button or `twrp reboot fastboot`.**
2. **Windows Driver Check (`PID_4EE0`):** If `fastboot devices` shows nothing / `< waiting for any device >` on Windows, Xiaomi's older 2016 `android_winusb.inf` omits `PID_4EE0` (Device Manager shows `Redmi Note 6 Pro` with **Code 28**). Open **Device Manager → Update driver → Browse → Let me pick → Android Device → `Android Bootloader Interface`**.
3. *(Standard AOSP `fastbootd` workflow — NOT yet executed against a live GSI on `tulip`)* Verify `fastbootd` and flash your GSI image:

```bash
fastboot devices
fastboot getvar is-userspace
fastboot getvar is-logical:system
fastboot flash system gsi_system.img
```

> ⚠️ **DO NOT blindly run `fastboot delete-logical-partition product`!**
> On live `tulip` hardware (`InfinityX`), `/dev/block/mapper/product` (`~598 MiB`) actively holds **`app/`, `priv-app/`, `framework/`, `overlay/`, `lib/`, and `lib64/`**. Moreover, **`~2.28 GiB` of unallocated free space already exists in `qti_dynamic_partitions`**, allowing `system` up to `~3.61 GiB` on that layout **without touching `product`**. Only consider removing `product` if your target GSI explicitly instructs it, you verified it fits no other way, and you accept that returning to regular dynamic ROMs later requires flashing a full dynamic ROM ZIP that recreates `product`.

4. **Return to OrangeFox for `Format Data` / Reboot:**
   - ⚠️ Hardware audit confirmed that on Xiaomi `tulip`'s bootloader (`aboot`), **`fastboot reboot recovery` reboots into the Android OS instead of recovery**; use the on-screen **`Reboot to Recovery`** button inside `fastbootd` (or hold **Volume Up + Power** during reboot).
   - If performing a clean GSI install, run **Wipe → Format Data** *(⚠️ **erases all user data**)* and reboot to System.

---

<a id="flash-guide"></a>
## ⚡ Safe Recovery Flash & Test Guide

> **Always download from the canonical release:** [`https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17)

### Safe Live Test (Does Not Overwrite Current Recovery)

```bash
fastboot boot recovery.img
```

*(Note on `tulip` bootloader: if running `fastboot boot` twice in a row, run `fastboot reboot bootloader` before the second boot.)*

### Permanent Flash

1. **From Fastboot (PC):**

```bash
fastboot flash recovery recovery.img
```

*(On Xiaomi `tulip` aboot, hold **Volume Up + Power** after `fastboot reboot` or run `adb reboot recovery` once in OS to enter recovery directly.)*

2. **Or flash the `.zip` package directly inside existing TWRP/OrangeFox:** **Install → select `OrangeFox-R12.0_F2FS-FBEv2-Unofficial-tulip.zip` → Swipe to Flash**.

---

<a id="kernel-a17"></a>
## ⚙️ A17 Kernel & Hardware Audit

- **Active Kernel:** Android 17 `Linux 4.19.325-cip136-st20-SouthWest-NG-0.23.0` (bundled at [`prebuilt/Image.gz-dtb`](prebuilt/Image.gz-dtb), `19,428,196` bytes, trimmed to the single `tulip` `SDM 636 PM660 + PM660L MTP E7T` DTB via [`ci/trim_dtb.py`](ci/trim_dtb.py)).
- **CI Integrity Checks:** Both staging and post-build `Validate size` steps verify exact kernel SHA-256, `4.19.325-cip136-st20-SouthWest-NG-0.23.0` version string, single `E7T` DTB inside the final `recovery.img`, command line `< 512` bytes, and compressed ramdisk `<= 33 MiB`.
- **Verified Drivers & Subsystems:** `NVTCapacitiveTouchScreen` (`NVT-ts`, `msmgpio 67`, `1080x2280`), `mdss_dsi_nt36672a_e7t_shenchao_fhdplus_video`, `QPNP SMB2` + `FG Gen3` (`power_supply/battery`, `bms`, `usb`), `qti-haptics`, `dwc3` USB FunctionFS (`ffs.adb`, `ffs.mtp`, `ffs.fastboot`), `F2FS` + `EXT4` + Device Mapper (`dm-0`..`dm-4`).

---

<a id="fixes"></a>
## 🛠️ Fixes Included in This Build

| Component | Previous Issue | Fix Implemented |
| :--- | :--- | :--- |
| **FBEv2 Decryption (A17 Verified)** | Encrypted `/data` inaccessible, settings lost on reboot, splash hang | Working QTI `keymaster@3.0`/`gatekeeper@1.0`/`qseecomd`, framework VINTF `manifest.xml`, `prepdecrypt` no-downgrade guard, `Keystore2` snapshot + `fscrypt_reload_de_keys` (A12–A16 & PIN pending confirmation) |
| **GSI Target Mapping** | `/system_image` & `/vendor_image` risked mismatched paths | Mapped cleanly to `/dev/block/mapper/system` and `/dev/block/mapper/vendor` in [`twrp.flags`](recovery/root/system/etc/twrp.flags) + `TW_INCLUDE_FASTBOOTD := true` |
| **Author, Avatar & Credits** | Default light theme, placeholder circle, compact credits header | `OF_MAINTAINER := Skylake159`, `styles/Black.xml` (`#000000` + `#ed6f02`), circular avatar & updated `/twres/credits.txt` (`36px` `credits_box` + DonationAlerts queued in `main` CI build) |
| **Lockscreen Unlock** | `real_gestures_enable=1` hid slider behind tiny 48px zone | Default visible Swipe-to-Unlock (`real_gestures_enable=0`, `navbar_disable=0`) + enlarged fallback gesture hitbox (`240px`) |
| **Touchscreen (`NVT-ts`) & Wake** | Boot blanking conflict hung touch on wake | Paired `TW_NO_SCREEN_BLANK := true` + `FOX_NO_BLANK_DT2W := 1` (removed `TW_SCREEN_BLANK_ON_BOOT`) |
| **Battery Reading (`0%`)** | Missing `health@2.1` HAL caused `0%` battery + log spam | Enabled `TW_USE_LEGACY_BATTERY_SERVICES := true` with `/sys/class/power_supply/battery` |
| **MTP & Device Name** | `mtp.gs0` failed with `EBUSY`; generic `tulip` name on Windows | Configured `ffs.mtp` (`18D1:4EE2`) + patched `mtp_MtpServer.cpp` (`Xiaomi` / `Redmi Note 6 Pro`) |
| **Dynamic Partitions & Loops** | `AB_OTA_UPDATER := true` default & `qti-vibrator` crash loop | Forced `AB_OTA_UPDATER := false` in [`device.mk`](device.mk), stripped broken vibrator HAL & bloated unused assets |

---

<a id="partitions"></a>
## 🔒 Partition Safety & Formatting

- **`/cust` (`mmcblk0p63`):** Selectable in Wipe (`twrp.flags`). Because dynamic `system_ext` (`dm-4`) maps extents inside `cust`, [`ci/apply_ci_patches.py`](ci/apply_ci_patches.py) calls `PartitionManager.Unmap_Super_Devices()` safely before formatting `/cust`.
- **Hardware-Critical Protection (`modem`, `persist`, `efs`, bootloader):** `persist`, `persist_image`, `firmware`, `modem`, `bluetooth`, `dsp`, `efs1`, `efs2`, `efsc`, `efsg`, `aboot`, `cmnlib`, `tz`, `rpm`, `keymaster`, `devcfg` are blocked from Wipe/Format/Flash UI (`canbewiped=0`) **and** hard-locked inside `partition.cpp` while keeping **Backup & Restore** active (`backup=1`).

---

<a id="whyred"></a>
## ⚠️ Note for Redmi Note 5 Pro (`whyred`) & `bouquet` Users

> **Device Compatibility Warning:** This OrangeFox R12.0 / TWRP build is strictly for **Xiaomi Redmi Note 6 Pro (`tulip`) ONLY**. **Xiaomi Redmi Note 5 Pro (`whyred`) is NOT supported** by this recovery image — **do NOT flash `tulip` `recovery.img` on `whyred`**.

- **Why are `Redmi Note 5 Pro` / `whyred` and `bouquet` referenced here?** Many users searching for **Redmi Note 5 Pro TWRP** or **Redmi Note 5 Pro OrangeFox** run unified `bouquet` Android 15/16/17 ROMs shared across `SDM636` siblings (`whyred` + `tulip`).
- **How `tulip` is connected to `whyred` (`Error 1` fix):** Unified `bouquet` ROM ZIPs pack `whyred`'s `832 MiB` `cust` partition geometry inside installer metadata instead of `tulip`'s `871,366,656`-byte `cust`, causing `Error 1: Block device cust size is too small` when flashing on Redmi Note 6 Pro (`tulip`).
- To patch `bouquet` ROM ZIP headers cleanly for `tulip` without using an unsupported recovery, use the dedicated companion tool: **[`Vektor010/bouquet-dynamic-partitions-fix`](https://github.com/Vektor010/bouquet-dynamic-partitions-fix)**.

---

<a id="cloud-build"></a>
## ☁️ Cloud Build & Persistent Cache

1. Open **[Actions → Build OrangeFox R12.0 (tulip) → Run workflow](https://github.com/Vektor010/OrangeFox-tulip-R12/actions/workflows/build_ofox.yml)**.
2. Choose `manifest_branch` (`fox_16.0`), `build_type` (`Unofficial`/`Beta`), and `skip_fbe_decryption` (`false` by default for FBEv2 decryption).
3. CI uses persistent `ccache` (`-M 6G`) and `GOCACHE` with rolling `github.run_id` keys and safe pruning within GitHub's `10 GiB` limit.
4. When `create_release` is enabled, artifacts upload directly to tag **`R12.0-A17`**.

---

<a id="author"></a>
## 👤 Maintainer, Support & Related Projects

- **Maintainer (`OF_MAINTAINER`):** **`Skylake159`** (GitHub: [`Vektor010`](https://github.com/Vektor010))
- **Latest Release (Unofficial `R12.0-A17`):** [`releases/tag/R12.0-A17`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17)
- **Support / Donate:** **[`donationalerts.com/r/nexcorepc`](https://www.donationalerts.com/r/nexcorepc)**
- **Telegram:** [`@skylake159`](https://t.me/skylake159) · **Channel:** [`@nexcorepc`](https://t.me/nexcorepc)
- **Companion `bouquet` / `whyred` ZIP Patcher:** [`Vektor010/bouquet-dynamic-partitions-fix`](https://github.com/Vektor010/bouquet-dynamic-partitions-fix) — fixes `Error 1` caused by `whyred` `cust` geometry inside unified `bouquet` ROMs.

---

<a id="topics"></a>
## 🏷️ GitHub Topics

`orangefox` · `twrp` · `orangefox-r12` · `fox-16` · `tulip` · `redmi-note-6-pro` · `redmi-note-5-pro` · `whyred` · `bouquet` · `sdm636` · `fbev2` · `encryption-fix` · `dynamic-partitions` · `gsi` · `fastbootd` · `f2fs` · `skylake159` · `android-recovery` · `github-actions`

---

<div align="center">

![Divider](assets/branding/cyber_60fps_divider.svg)

### 🌐 NexCore PC Ecosystem & Socials · Vektor010

> Follow new releases, optimization tools, configs, and updates:

[![Telegram](https://img.shields.io/badge/Telegram-%40nexcorepc-050814?style=for-the-badge&logo=telegram&logoColor=00F5FF)](https://t.me/nexcorepc/)
[![Author](https://img.shields.io/badge/Telegram-%40skylake159-050814?style=for-the-badge&logo=telegram&logoColor=10B981)](https://t.me/skylake159)
[![GitHub](https://img.shields.io/badge/GitHub-Vektor010-050814?style=for-the-badge&logo=github&logoColor=00F0FF)](https://github.com/Vektor010)
[![Donate](https://img.shields.io/badge/Donate-nexcorepc-050814?style=for-the-badge&logo=ko-fi&logoColor=F59E0B)](https://www.donationalerts.com/r/nexcorepc)

<br>

<sub>If this project helped you — drop a ⭐ Star on <a href="https://github.com/Vektor010/OrangeFox-tulip-R12">Vektor010/OrangeFox-tulip-R12</a> and join our Telegram community!</sub>

</div>
