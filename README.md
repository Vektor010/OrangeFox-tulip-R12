<!-- 1. Project Banner & 2. Language Switch -->
<div align="center">

<a href="https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17">
  <img src="assets/branding/hero_orangefox_r12.jpg" width="820" alt="OrangeFox R12.0 · Xiaomi Redmi Note 6 Pro (tulip) · FBEv2 Decryption"/>
</a>

# 🦊 OrangeFox R12.0 · Redmi Note 6 Pro (`tulip`)

**Beginner-Friendly Touchscreen Recovery · FBEv2 Decryption (Android 16 & 17 Verified) · Dynamic Partitions & GSI Ready**

<a id="language-switch"></a>

[![English](https://img.shields.io/badge/Language-English-0F766E.svg?style=flat-square)](README.md)
[![Русский](https://img.shields.io/badge/Язык-Русский-6D28D9.svg?style=flat-square)](README.ru.md)

[![FBEv2](https://img.shields.io/badge/FBEv2_Decryption-VERIFIED_(A16_%26_A17)-10B981?style=flat-square&logo=shield&logoColor=FFFFFF)](#encryption-fix)
[![Release](https://img.shields.io/badge/Unofficial_Release-R12.0--A17-0F766E?style=flat-square&logo=github&logoColor=FFFFFF)](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17)
[![Device](https://img.shields.io/badge/Device-Redmi_Note_6_Pro_(tulip)-D97706?style=flat-square&logo=xiaomi&logoColor=FFFFFF)](#compatibility)

![Divider](assets/branding/cyber_60fps_divider.svg)

</div>

> **Quick Navigation:** [Download Recovery](#download) · [First-Time Install](#installation) · [Flash GSI](#gsi-guide) · [Encryption Fix](#encryption-fix) · [Troubleshooting](#faq) · [Developer Docs](docs/TECHNICAL.md)

<details>
<summary>📋 Full Table of Contents (Click to Expand)</summary>

1. [Project Banner & Language Switch](#language-switch)
2. [About This Recovery](#about)
3. [Main Features](#features)
4. [Encryption Fix (`FBEv2`)](#encryption-fix)
5. [Download Recovery](#download)
6. [Installation Guide (Step-by-Step)](#installation)
7. [GSI Installation Guide](#gsi-guide)
8. [Compatibility & `whyred` Notice](#compatibility)
9. [Important Warnings](#warnings)
10. [FAQ / Troubleshooting](#faq)
11. [Changelog](#changelog)
12. [Build Instructions](#build)
13. [Credits](#credits)
14. [License](#license)

</details>

---

<a id="about"></a>
## 📱 About This Recovery

**OrangeFox Recovery R12.0** (`fox_16.0`) is a modern, touch-friendly custom recovery built specifically for **Xiaomi Redmi Note 6 Pro (`tulip`)** with **Android 17 kernel support** and **retrofitted dynamic partitions**.

Think of custom recovery as a safe mini-system that runs separately from Android so you can:
- **Install custom ROMs (`.zip`) and GSI system images (`.img`)** without losing access to your storage.
- **Back up your entire system and critical phone IDs (IMEI / Modem / EFS)** before experimenting.
- **Restore or fix a broken Android installation** even if Android itself no longer boots.

- **Key terms explained simply:**
  - **Custom ROM (`.zip`):** A full Android package made specifically for `tulip` containing system + vendor + firmware patches.
  - **GSI (`.img`):** A Generic System Image (pure Android system image) that runs on top of your existing vendor partition.
  - **Fastboot (bootloader) vs `fastbootd`:** Regular `fastboot` flashes recovery/boot images before Android starts; **`fastbootd`** runs inside OrangeFox so a PC can safely resize dynamic partitions for large GSI images.

> 🧑‍💻 *Looking for kernel details, HALs, ELF pruning, or CI configs? Read the dedicated [Developer & Hardware Audit Docs](docs/TECHNICAL.md).*

---

<a id="features"></a>
## ✨ Main Features

| Feature | What It Means for You |
| :--- | :--- |
| **Working FBEv2 Decryption** | Automatically unlocks internal storage on encrypted **Android 17** (screen-lock-free verified on Build 19) and **Android 16** (with or without password on Build 17) |
| **Android 17 Kernel (`4.19.325`)** | Smooth display, working touchscreen & wake (`NVT-ts`), accurate battery percentage, USB `MTP`, and `mq-deadline` (`512 KB`) eMMC I/O tuning |
| **Dynamic Partitions + `fastbootd`** | Safe flashing targets for dynamic ROMs and built-in `fastbootd` mode for resizing large GSIs |
| **Partition Safety Locks** | Critical `Persist`, `Modem`, `EFS`, and bootloader partitions are protected against accidental wiping while keeping Backup enabled |
| **Beginner-Friendly UI** | Clean Dark + Orange theme, classic Swipe-to-Unlock bar enabled by default, and custom `Skylake159` About page |

---

<a id="encryption-fix"></a>
## 🔐 Encryption Fix (`FBEv2`)

### What Decryption Fix Solves

On older recoveries, booting into recovery on an encrypted Android ROM meant your `/sdcard` folders looked like random characters (`u9aBx...`) and OrangeFox lost all settings on every reboot. With this build, internal storage decrypts automatically at startup so backups, downloads, MTP transfer, and saved recovery settings all work seamlessly.

<div align="center">

![FBEv2 Decryption Pipeline](assets/branding/fbev2_chain_en.svg)

</div>

### Honest Verification Status

| Scenario | Status | Details |
| :--- | :--- | :--- |
| **Android 16 (`InfinityX 3.12`), no screen lock** | 🟢 **VERIFIED** | Tested on Build 16/17 hardware cold boot (`twrp.decrypt.done=true`, `/data/media/0` unlocked, `0` errors in `recovery.log`) |
| **Android 16 (`InfinityX 3.12`), password screen lock** | 🟢 **VERIFIED** | Tested on Build 17: prompts for password, unlocks `/data`, and exposes all storage folders cleanly |
| **Android 17 (`InfinityX 4.3`, `SDK 37`), no screen lock** | 🟢 **VERIFIED** | Tested on **Build 19** cold boot (`17.0.0 / 2026-12-01` Keymaster alignment, `twrp.decrypt.done=true`, readable `/sdcard` & `/sdcard/Fox`) |
| **Android 17 (`SDK 37`), PIN/password lock** | ⚪ **NOT TESTED YET** | No-lock Android 17 decryption is verified on Build 19; PIN/password prompt on Android 17 awaits live testing |
| **Encrypted Android 12–15 ROMs** | ⚪ **NOT TESTED YET** | Build 19 `17.0.0 / 2026-12-01` header & `prepdecrypt` lock satisfies Keymaster upward compatibility in design, awaiting user reports on A12–A15 |

<details>
<summary>What to do if internal storage still looks encrypted?</summary>

1. **What you need:** Your phone + USB cable (or MicroSD if copying logs).
2. **What to check:** Open **Menu → About** and confirm the build variant shows **`F2FS-FBEv2`** (not `NoEnc`).
3. **What to do:** If you have a screen PIN/password set in Android and decryption fails when entering it, temporarily remove the screen lock in Android Security Settings, reboot back into OrangeFox to verify storage unlocks, or back up `/data` cleanly via MTP while unlocked in Android.
4. **How to verify success:** Open **Files** in OrangeFox — you should see real folder names like `Download`, `DCIM`, `Pictures`, and `Fox`.
5. **What if it still fails:** Check [`R12.0-A17`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17) to make sure you did not boot an older recovery copy from flash memory.

</details>

---

<a id="download"></a>
## 📥 Download Recovery

> **Always download from the canonical release link:**
> **[`https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17)**

| File on Release Page | When to Download It |
| :--- | :--- |
| **`recovery.img`** | Use when installing OrangeFox **from a PC via Fastboot** (`fastboot flash recovery recovery.img`) |
| **`OrangeFox-R12.0_F2FS-FBEv2-Unofficial-tulip.zip`** | Use when updating **inside an already-installed TWRP or OrangeFox** (`Install → choose .zip`) |
| **`SHA256SUMS.txt`** | Optional checksum file to verify your download was not corrupted |

---

<a id="installation"></a>
## ⚙️ Installation Guide

> [!TIP]
> **New to flashing `tulip`?** Our companion repository **[`Vektor010/bouquet-dynamic-partitions-fix`](https://github.com/Vektor010/bouquet-dynamic-partitions-fix)** has beginner walkthroughs for everything around this recovery:
> [Getting Started](https://github.com/Vektor010/bouquet-dynamic-partitions-fix/blob/main/docs/en/GETTING_STARTED.md) · [Windows USB Drivers](https://github.com/Vektor010/bouquet-dynamic-partitions-fix/blob/main/drivers/README.md) · [Fastboot Cheat Sheet](https://github.com/Vektor010/bouquet-dynamic-partitions-fix/blob/main/docs/en/FASTBOOT_CHEAT_SHEET.md) · [Partitions Explained (`super`/`cust`)](https://github.com/Vektor010/bouquet-dynamic-partitions-fix/blob/main/docs/en/PARTITIONS_EXPLAINED.md) · [IMEI/Persist Backup](https://github.com/Vektor010/bouquet-dynamic-partitions-fix/blob/main/docs/en/BACKUP_AND_RESTORE.md) · [GSI Beginner Guide](https://github.com/Vektor010/bouquet-dynamic-partitions-fix/blob/main/docs/en/GSI_INSTALLATION.md)

### 1. First-Time Install via PC (Fastboot)

1. **What you need:** PC with [Android Platform Tools (`fastboot` / `adb`)](https://developer.android.com/tools/releases/platform-tools), USB cable, **unlocked bootloader** on `tulip`.
2. **What to download:** Download **`recovery.img`** from [`R12.0-A17`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17) into your `platform-tools` folder.
3. **Steps:**
   - Power off the phone, then hold **Volume Down + Power** until the Fastboot bunny/logo appears.
   - Connect USB to your PC and test-boot first (does not touch your existing recovery):

```bash
fastboot boot recovery.img
```

   - Once verified, reboot to Fastboot again (**Reboot → Bootloader**) and flash permanently:

```bash
fastboot flash recovery recovery.img
```

4. **Which buttons to press:** Immediately hold **Volume Up + Power** while running `fastboot reboot` (or after powering on) until the OrangeFox splash appears. *(Warning: on `tulip`'s bootloader, `fastboot reboot recovery` boots into Android OS instead of recovery!)*
5. **How to verify success:** OrangeFox boots cleanly, shows touch response, real battery percentage, and **Files** lists your normal storage folders.
6. **What if an error happens:** If `fastboot` shows `< waiting for any device >`, reconnect the USB-2.0 cable/port or install Xiaomi/Google USB drivers on Windows. If running `fastboot boot` twice in a row hangs, run `fastboot reboot bootloader` first.

---

### 2. Update Inside Existing TWRP or OrangeFox (No PC)

1. **What you need:** Existing working TWRP or OrangeFox on `tulip`.
2. **What to download:** **`OrangeFox-R12.0_F2FS-FBEv2-Unofficial-tulip.zip`** copied to Internal Storage or MicroSD.
3. **Steps:** Open OrangeFox → select the `.zip` → flash → reboot back to Recovery.
4. **Buttons to tap:** **Files (or Install) → tap `OrangeFox-R12.0_F2FS-FBEv2-Unofficial-tulip.zip` → Swipe to Install → Reboot Recovery**.
5. **How to verify success:** After automatic reboot into OrangeFox, open **Menu → About** and confirm version **`R12.0`** and variant **`F2FS-FBEv2`**.
6. **What if an error happens:** If ZIP signature/file check fails, re-download the `.zip` and check against `SHA256SUMS.txt`. Never flash recovery ZIPs meant for other Xiaomi devices.

---

### 3. Recommended First Backup (IMEI, Modem, Persist & System Data)

> ⚠️ **Always make a backup BEFORE wiping or flashing any ROM or GSI!**

1. **What you need:** At least `4–8 GB` free space on MicroSD or USB-OTG (recommended) or Internal Storage.
2. **What to download:** Nothing extra needed.
3. **Steps:** Open the Backup screen, check critical partitions, and swipe to save.
4. **Buttons to tap:** **Backup** → select **`Boot`**, **`Persist`**, **`Modem`**, **`EFS`**, and optionally **`Data`** → choose **Select Storage** (`MicroSD` / `USB-OTG`) → **Swipe to Back Up**.
5. **How to verify success:** Log displays `Backup Completed` with `0` errors and creates a dated folder inside `/Fox/BACKUPS/`.
6. **What if an error happens:** If `Not enough space`, uncheck `Data` (back up only `Boot`, `Persist`, `Modem`, `EFS` — under `200 MB` total) or switch target storage to MicroSD.

---

### 4. Installing a Regular ROM (`.zip`)

1. **What you need:** Full custom ROM `.zip` built for `tulip` (`Redmi Note 6 Pro`).
2. **What to download:** Your chosen ROM `.zip` (plus `GApps` / `Magisk` if required by the ROM's post).
3. **Steps:**
   - Wipe caches if updating the same ROM, **or** format data if switching from a different ROM.
   - Flash the ROM `.zip` and reboot.
4. **Buttons to tap:**
   - **Files → tap ROM `.zip` → Swipe to Install**.
   - *(Clean flash only)*: **Wipe → Format Data** → type **`yes`** → confirm *(⚠️ **deletes all personal files, photos, apps, and `/sdcard`**)*.
   - Tap **Reboot → System**.
5. **How to verify success:** Progress bar reaches the end cleanly (`Process ended with no errors` / `status 0`) and Android boots within 2–5 minutes.
6. **What if an error happens:** If a `bouquet` ROM ZIP stops with `Error 1: Block device cust size is too small`, see the [`whyred` / `bouquet` note](#compatibility) below to patch the ROM ZIP header cleanly for `tulip`.

---

<a id="gsi-guide"></a>
## 🚀 GSI Installation Guide

> 📖 *Want an even simpler step-by-step GSI walkthrough with driver screenshots/tips and partition visuals? See the [Beginner GSI Guide in `bouquet-dynamic-partitions-fix`](https://github.com/Vektor010/bouquet-dynamic-partitions-fix/blob/main/docs/en/GSI_INSTALLATION.md).*

### Why Does `system` Partition Size Change?

`tulip` uses **dynamic partitions** (`qti_dynamic_partitions` pooled across `system`, `vendor`, and `cust`). Your **currently installed ROM** decides how big logical `system` is:
- For example, on one tested `InfinityX 3.12` (Android 16, `64 GB`) install, logical `system` was **`~1.33 GiB`**, while **`~2.28 GiB`** remained unallocated free space in the dynamic pool. *(These numbers vary by ROM and device storage — do not assume they are fixed!)*
- **`Install Image` inside OrangeFox** writes directly into the existing `system` size (`<= current size`), whereas **`fastbootd`** can dynamically expand `system` into the free pool for larger GSIs.

### Which Method Should You Choose?

| Method | Requirement | Best For | Current Audit Status |
| :--- | :--- | :--- | :--- |
| **Method 1: OrangeFox `Install Image`** | No PC | GSIs fitting inside your current `system` size (e.g. `<= 1.33 GiB` on the example layout) | 🟢 **Target Verified:** `/system_image` writes safely to `/dev/block/mapper/system` without touching `super` metadata |
| **Method 2: Built-in `fastbootd`** | PC + USB cable | Larger GSIs (`1.5 – 3.5 GB+`) needing automatic partition resize | 🟡 **Partial Audit:** Entering `fastbootd` (`Menu → Reboot → Fastboot`, `VID_18D1&PID_4EE0`) verified; live `fastboot flash system` **not yet tested on GSI** |

---

### Method 1: Install GSI via OrangeFox `Install Image` (No PC)

1. **What you need:** Unlocked bootloader, OrangeFox installed, GSI `.img` smaller than your current logical `system` size.
2. **What to download:** Download and **extract** your GSI archive on PC or phone so you have an uncompressed `.img` file (not `.img.xz`).
3. **Steps:** Copy the `.img` to MicroSD/Internal Storage, flash it to **`System Image`**, format data (if switching ROMs), and reboot.
4. **Buttons to tap:**
   - **Files → Install Image** → tap your `gsi.img` → select **`System Image`** → **Swipe to Flash**.
   - **Wipe → Format Data** → type **`yes`** → confirm *(⚠️ **deletes all user photos, downloads, apps, and internal storage**)* → **Reboot → System**.
5. **How to verify success:** Image flash completes with no size errors and the GSI boots to the setup wizard.
6. **What if an error happens:** If you see `Size of image is larger than target device`, your GSI `.img` exceeds your current `system` size — use **Method 2 (`fastbootd`)** below.

<details>
<summary>🧪 Experimental (No PC, Advanced): Resize <code>system</code> in Terminal with <code>lptools</code></summary>

> ⚠️ **Not Live-Tested on GSI:** Command syntax below (`Usage: /system/bin/lptools resize <partition name> <newsize>`) is verified in our binary, **but live resizing + flashing a large GSI without PC has not been hardware-tested yet**.

```bash
lptools free
lptools resize system 3758096384
```

*(Only run if `lptools free` shows enough free bytes; reboot recovery afterward before flashing `System Image`.)*

</details>

---

### Method 2: Install Large GSI (`1.5 – 3.5+ GB`) via `fastbootd` (PC)

> *(Note: Entering `fastbootd` via GUI is hardware-verified on `tulip`; the `fastboot flash system` workflow below follows standard AOSP `fastbootd` steps and has **not yet been executed against a live GSI** in our test run.)*

1. **What you need:** PC with `platform-tools`, USB cable, extracted GSI `.img`.
2. **What to download:** Your target ARM64 A/B (`treble_arm64_bvN` / `bgN`) GSI `.img` file.
3. **Steps:**
   - Enter `fastbootd` from OrangeFox (**do NOT use `adb reboot fastboot` — on `tulip`'s bootloader it does not start `fastbootd`!**).
   - Connect USB and verify `fastbootd` connection:

```bash
fastboot devices
fastboot getvar is-userspace
```

   - Flash your GSI image to dynamic `system`:

```bash
fastboot flash system gsi_system.img
```

4. **Buttons to tap (on phone):**
   - To enter `fastbootd`: **Menu → Reboot → Fastboot**.
   - After flashing finishes, tap **`Reboot to Recovery`** right on the phone's `fastbootd` screen *(⚠️ do **not** rely on `fastboot reboot recovery` from bootloader — on `tulip` it boots Android OS instead!)*.
   - Back in OrangeFox: **Wipe → Format Data** (`yes` — ⚠️ **erases all user data!**) → **Reboot → System**.
5. **How to verify success:** `fastboot getvar is-userspace` returns `yes`, `fastboot flash system` completes `OKAY`, and your GSI boots after Format Data.
6. **What if an error happens:**
   - **Windows shows `< waiting for any device >`:** Xiaomi's older 2016 `android_winusb.inf` does not recognize `fastbootd` (`VID_18D1&PID_4EE0`, Code 28). Open **Device Manager → `Redmi Note 6 Pro` → Update Driver → Browse → Let me pick → Android Device → `Android Bootloader Interface`**.
   - **About `delete-logical-partition product`:** ⚠️ **Do NOT blindly delete `product`!** On tested `tulip` ROMs (`InfinityX`), `/dev/block/mapper/product` (`~598 MiB`) actively contains `app`, `priv-app`, `framework`, and `overlay`, and `~2.28 GiB` free pool already allows expanding `system` up to `~3.61 GiB` without touching `product`. Deleting `product` also breaks returning to normal dynamic ROMs until you flash a full dynamic ROM ZIP that recreates it.

---

<a id="compatibility"></a>
## 📋 Compatibility & `whyred` Notice

| Device / Codename | Support Status | Notes |
| :--- | :--- | :--- |
| **Xiaomi Redmi Note 6 Pro (`tulip`)** | 🟢 **SUPPORTED** | Target device for this recovery (`SDM636`, `E7T`, retrofitted dynamic partitions) |
| **Xiaomi Redmi Note 5 Pro (`whyred`)** | 🔴 **NOT SUPPORTED** | **Do NOT flash `tulip` `recovery.img` on `whyred`!** Different display/DTB/partition layout |

### ⚠️ Important Note for Redmi Note 5 Pro (`whyred`) & `bouquet` Users

Users searching for **Redmi Note 5 Pro TWRP** or **Redmi Note 5 Pro OrangeFox** often encounter unified **`bouquet`** Android 15/16/17 ROMs shared between `whyred` and `tulip`:
- Because unified `bouquet` ROM ZIPs bundle `whyred`'s `832 MiB` `cust` header instead of `tulip`'s `871,366,656`-byte `cust`, flashing them on Redmi Note 6 Pro triggers **`Error 1: Block device cust size is too small`**.
- To fix `Error 1` cleanly inside `bouquet` ROM ZIPs for `tulip` without using an incompatible recovery, use our separate companion project: **[`Vektor010/bouquet-dynamic-partitions-fix`](https://github.com/Vektor010/bouquet-dynamic-partitions-fix)**.

---

<a id="warnings"></a>
## ⚠️ Important Warnings

1. **`Format Data` deletes EVERYTHING on Internal Storage:** Always copy photos, downloads, and backups off the phone first.
2. **Never flash images from `whyred` or any other device:** Only flash `tulip`-specific recovery images (`recovery.img` / `.zip`).
3. **Never wipe `Persist`, `Modem`, `EFS`, or `Bootloader` partitions:** Losing `EFS`/`Persist` can permanently destroy IMEI, Wi-Fi/Bluetooth MAC, and sensors.
4. **Leave `Cust` untouched during normal GSI or ROM installs:** Active dynamic partitions store extents inside `cust`.
5. **Do not confuse `fastboot` and `fastbootd`:** Bootloader `fastboot` (bunny logo) flashes `recovery.img`; `fastbootd` (entered from OrangeFox **Menu → Reboot → Fastboot**) is required for resizing dynamic `system` when flashing big GSIs.

---

<a id="faq"></a>
## ❓ FAQ / Troubleshooting

<details>
<summary>Why is this OrangeFox R12.0 instead of R12.1?</summary>

`R12.0` is the latest upstream core version in OrangeFox (`fox_16.0`, Android 16/17 base) — newer than `R11.1`/`R11.3`. There is no `R12.1` core release upstream.

</details>

<details>
<summary>OrangeFox stays on the splash animation for ~15–20 seconds — is it stuck?</summary>

No, `~15–20` seconds is normal when `FBEv2` decryption and the full `portrait_hdpi` theme initialize on Snapdragon 636. If it stays frozen longer than 1 minute, make sure you flashed the latest [`R12.0-A17`](https://github.com/Vektor010/OrangeFox-tulip-R12/releases/tag/R12.0-A17) build (not an old pre-VINTF test build).

</details>

<details>
<summary>Why does Windows show "&lt; waiting for any device &gt;" in fastbootd?</summary>

Old Xiaomi 2016 USB drivers don't recognize `fastbootd` (`VID_18D1&PID_4EE0`). Open **Windows Device Manager → `Redmi Note 6 Pro` (Code 28) → Update Driver → Browse my computer → Let me pick → Android Device → `Android Bootloader Interface`**.

</details>

<details>
<summary>Running `fastboot reboot recovery` booted Android instead of OrangeFox!</summary>

Xiaomi `tulip`'s bootloader (`aboot`) ignores the `recovery` flag in `fastboot reboot recovery` and boots Android OS instead. Hold **Volume Up + Power** during reboot, or tap **`Reboot to Recovery`** on the phone's `fastbootd` screen.

</details>

<details>
<summary>ROM installation failed with "Error 1: Block device cust size is too small"</summary>

Your `bouquet` ROM ZIP carries `whyred`'s `cust` header size instead of `tulip`'s. Patch the ZIP cleanly using [`Vektor010/bouquet-dynamic-partitions-fix`](https://github.com/Vektor010/bouquet-dynamic-partitions-fix).

</details>

---

<a id="changelog"></a>
## 📝 Changelog

- **Build 19 (`R12.0-A17` · `F2FS-FBEv2` · Current):**
  - Aligned `recovery.img` boot header (`17.0.0 / 2026-12`, `0x220001ac`), `PLATFORM_SECURITY_PATCH := 2026-12-01`, `BOOT_SECURITY_PATCH := 2026-12-01`, and `prepdecrypt.sh` (`17` / `2026-12-01` lock) — eliminated the TrustZone `-38` splash hang on Android 17 and verified cold-boot screen-lock-free `FBEv2` decryption on **Android 17 (`InfinityX 4.3`, `SDK 37`)**.
  - Enabled `mq-deadline` eMMC scheduler, `read_ahead_kb=512`, and `iostats=0` in `init.recovery.qcom.rc`, removed duplicate `androidboot.super_partition=system` from `BOARD_KERNEL_CMDLINE`, and accelerated CI manifest sync (`repo sync -j16`).
  - Reduced `credits_font` to `34px` and tightened `credits.txt` line widths for clean `1080x2280` rendering.
- **Build 17 (`F2FS-FBEv2`):**
  - Verified `FBEv2` decryption on **Android 16 (`InfinityX 3.12`)** both without a screen lock and with a password screen lock (`QTI` blobs + framework VINTF `manifest.xml` + `prepdecrypt` SPL guard + `vold` `Keystore2` snapshot & `fscrypt_reload_de_keys`).
  - Pruned 17 unused vendor libraries so compressed ramdisk fits within `tulip`'s `33 MiB` limit.
  - Mapped `/system_image` and `/vendor_image` cleanly to `/dev/block/mapper/*` in `twrp.flags`.
  - Bundled live `4.19.325-cip136-st20-SouthWest-NG-0.23.0` kernel (`E7T` single DTB), `NVT-ts` wake fix, legacy battery `%`, `ffs.mtp` (`Xiaomi / Redmi Note 6 Pro`), visible Swipe-to-Unlock, `/cust` safe unmap, critical partition locks, and `credits_box` About screen.

---

<a id="build"></a>
## 🛠️ Build Instructions

The easiest way to build your own image without local Linux setup is **GitHub Actions**:
1. Open **[Actions → Build OrangeFox R12.0 (tulip) → Run workflow](https://github.com/Vektor010/OrangeFox-tulip-R12/actions/workflows/build_ofox.yml)**.
2. Keep `manifest_branch = fox_16.0` and `skip_fbe_decryption = false` (enables FBEv2 decryption).
3. Download `.img` and `.zip` outputs from workflow artifacts (or tag `R12.0-A17` if `create_release` is checked).

*(For local AOSP/OrangeFox device tree details, `ccache` CI flags, and patch scripts, see [`docs/TECHNICAL.md`](docs/TECHNICAL.md).)*

---

<a id="credits"></a>
## 👥 Credits

- **Maintainer (`OF_MAINTAINER`):** **`Skylake159`** ([`Vektor010`](https://github.com/Vektor010))
- **Special Thanks (`FBEv2` & Android 17 Encryption):** **[`xyz-sundram`](https://github.com/xyz-sundram)** ([`@sundramsg`](https://t.me/sundramsg) · [`sundrams-playground`](https://github.com/sundrams-playground)) — for generously sharing his `bouquet` trees, Android 17 `FBEv2` / `Keystore2` decryption patches (`ofox-bouquet`), and the [`SouthWest-NG 4.19.325`](https://github.com/sundrams-playground/android_kernel_xiaomi_sdm660_southwest-ng) kernel that made decryption work across Android 16 & 17.
- **Support the Project:** **[`donationalerts.com/r/nexcorepc`](https://www.donationalerts.com/r/nexcorepc)**
- **Upstream Projects:** **OrangeFox Recovery Team** (`fox_16.0`), **TeamWin Recovery Project (`TWRP`)**, and **[`pix106`](https://github.com/pix106)** (`SouthWest-NG 0.23.0` kernel base).

---

<a id="license"></a>
## 📄 License

This repository uses the **REUSE (`v3.3`)** multi-license model — see [`LICENSE`](LICENSE), [`REUSE.toml`](REUSE.toml), [`LICENSES/`](LICENSES/), and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md):

- **CI Scripts, `device.mk` & OrangeFox Recovery Integration:** [`GPL-3.0-or-later`](LICENSES/GPL-3.0-or-later.txt) (for `device.mk`, `ci/trim_dtb.py`, `.github/workflows/build_ofox.yml`, and compiled OrangeFox recovery images per [`gitlab.com/OrangeFox`](https://gitlab.com/OrangeFox)).
- **Makefiles With Inline SPDX Headers:** [`Apache-2.0`](LICENSES/Apache-2.0.txt) ONLY on files carrying inline `Apache-2.0` SPDX headers (`Android.bp`, `Android.mk`, `AndroidProducts.mk`, `BoardConfig.mk`, `fox_tulip.mk`, `twrp_tulip.mk`, `vendorsetup.sh`, with restored upstream AOSP/TWRP/SebaUbuntu/OrangeFox copyright notices); files without inline SPDX (`recovery.fstab`, `system.prop`, `twrp.flags`, `system/etc/vintf/*`) remain **`UNKNOWN`** ([`LicenseRef-Unconfirmed-Upstream`](LICENSES/LicenseRef-Unconfirmed-Upstream.txt)), and [`ci/apply_ci_patches.py`](ci/apply_ci_patches.py) stays **`PENDING`** (`xyz-sundram` patch license unconfirmed).
- **Recovery Init Scripts:** [`BSD-3-Clause`](LICENSES/BSD-3-Clause.txt) on `recovery/root/init.recovery.qcom.rc` and `recovery/root/init.recovery.usb.rc` (`The Linux Foundation`, `OrangeFox`, `Vektor010`).
- **Prebuilt Kernel (`prebuilt/Image.gz-dtb` & `.ikconfig`):** [`GPL-2.0-only`](LICENSES/GPL-2.0-only.txt) — source identified at [`sundrams-playground/android_kernel_xiaomi_sdm660_southwest-ng`](https://github.com/sundrams-playground/android_kernel_xiaomi_sdm660_southwest-ng) (`bouquet`, commit `53e100cb852422ab6d555e83b6b2d7f1b6276448`, `xyz-sundram` atop `pix106` `0.23.0`); details in [`docs/KERNEL_SOURCE.md`](docs/KERNEL_SOURCE.md). Byte-for-byte reproducibility is **not verified** and GPL-2.0 Section 3 release source bundle mirroring remains **`PENDING`**.
- **Original Documentation & Original Vector SVGs (`README*.md`, `docs/`, `assets/branding/*.svg`):** [`CC-BY-4.0`](LICENSES/CC-BY-4.0.txt) *(third-party OrangeFox/Xiaomi marks in `hero_orangefox_r12.jpg` and personal portrait `maintainer.png` are excluded).*
- **Proprietary Vendor Blobs (`recovery/root/` ELF binaries & vendor VINTF):** **`PENDING`** — Proprietary to Qualcomm Technologies, Inc. / Xiaomi Inc. ([`LicenseRef-Proprietary-Qualcomm-Xiaomi`](LICENSES/LicenseRef-Proprietary-Qualcomm-Xiaomi.txt)); listing them in `THIRD_PARTY_NOTICES.md` grants **NO redistribution permission**.

---

**GitHub Topics:** `orangefox` · `twrp` · `orangefox-r12` · `fox-16` · `tulip` · `redmi-note-6-pro` · `redmi-note-5-pro` · `whyred` · `bouquet` · `sdm636` · `fbev2` · `encryption-fix` · `dynamic-partitions` · `gsi` · `fastbootd` · `f2fs` · `skylake159` · `android-recovery` · `github-actions`

<div align="center">

![Divider](assets/branding/cyber_60fps_divider.svg)

### 🌐 NexCore PC Ecosystem & Socials · Vektor010

> Follow new releases, optimization tools, configs, and updates:

<br>

<a href="https://t.me/nexcorepc/"><img src="https://img.shields.io/badge/Telegram-%40nexcorepc-050814?style=for-the-badge&logo=telegram&logoColor=00F5FF" alt="Telegram @nexcorepc"/></a> &nbsp;&nbsp; <a href="https://github.com/Vektor010"><img src="https://img.shields.io/badge/GitHub-Vektor010-050814?style=for-the-badge&logo=github&logoColor=00F0FF" alt="GitHub Vektor010"/></a> &nbsp;&nbsp; <a href="https://www.donationalerts.com/r/nexcorepc"><img src="https://img.shields.io/badge/Donate-nexcorepc-050814?style=for-the-badge&logo=ko-fi&logoColor=F59E0B" alt="Donate nexcorepc"/></a>

<br><br>

<sub>If this project helped you — drop a ⭐ Star on <a href="https://github.com/Vektor010/OrangeFox-tulip-R12">Vektor010/OrangeFox-tulip-R12</a> and join our Telegram community!</sub>

</div>
