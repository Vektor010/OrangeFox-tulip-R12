<div align="center">

# Linux Kernel GPL-2.0 Source & Build Reference (`prebuilt/Image.gz-dtb`)

[![License: GPL-2.0-only](https://img.shields.io/badge/Kernel%20License-GPL--2.0--only-00F0FF.svg?style=flat-square)](../LICENSES/GPL-2.0-only.txt)
[![Back to THIRD_PARTY_NOTICES](https://img.shields.io/badge/Notices-THIRD__PARTY__NOTICES-8B5CF6.svg?style=flat-square)](../THIRD_PARTY_NOTICES.md)

![Divider](../assets/branding/cyber_60fps_divider.svg)

</div>

This document provides the complete upstream source identification, configuration, toolchain specification, downstream patch list, and DTB post-processing workflow for [`prebuilt/Image.gz-dtb`](../prebuilt/Image.gz-dtb) to support GNU General Public License version 2 (`GPL-2.0-only`) compliance.

> [!IMPORTANT]
> **Scope & Reproducibility Notice:**
> 1. `GPL-2.0-only` applies **strictly to the Linux kernel binary** (`prebuilt/Image.gz-dtb`) and its accompanying kernel config (`prebuilt/Image.gz-dtb.ikconfig`), **NOT** to the entire `OrangeFox-tulip-R12` repository (`LICENSE` / `REUSE.toml` maintain separate per-component licenses).
> 2. **Byte-for-byte reproducibility is NOT verified:** A clean Linux control rebuild on commit `53e100cb852422ab6d555e83b6b2d7f1b6276448` has **not** been executed in this audit environment (Windows host without WSL / Linux / AOSP Clang `r596125`), and the prebuilt kernel originated inside an external `InfinityX` ROM build (`#1 SMP PREEMPT Sun Dec 6 16:03:59 UTC 2026`).
> 3. Under **GPL-2.0 Section 3**, anyone distributing binaries containing `prebuilt/Image.gz-dtb` must accompany releases with the full Corresponding Source archive (not only a link) or a valid Section 3(b) written offer.

---

## 1. Exact Identified Source & Upstream Lineage

| Attribute | Value |
| :--- | :--- |
| **Target Prebuilt Binary** | `prebuilt/Image.gz-dtb` (`19,428,196` bytes; gzip `Image` = `18,991,092` B, decompressed = `42,285,080` B, appended DTB = `437,104` B) |
| **Binary SHA-256** | `e42112af59ffccf1f5aaac02204dafdae5283274eedc8baef86c03db35edc986` |
| **Kernel Banner (`utsrelease`)** | `Linux version 4.19.325-cip136-st20-SouthWest-NG-0.23.0 (build-user@build-host)` |
| **Build Timestamp** | `#1 SMP PREEMPT Sun Dec 6 16:03:59 UTC 2026` |
| **Source Repository** | https://github.com/sundrams-playground/android_kernel_xiaomi_sdm660_southwest-ng |
| **Branch** | `bouquet` |
| **Identified Commit** | `53e100cb852422ab6d555e83b6b2d7f1b6276448` (`2026-11-20T04:37:26Z`, `xyz-sundram <sundaramxd@outlook.com>`) |
| **Upstream Base Repository** | https://github.com/pix106/android_kernel_xiaomi_sdm660_southwest-ng (branch `0.23.0`, commit `cff390118b0803a60f332bf0f39ab0289bbb0195`) |
| **Kernel License** | `GPL-2.0-only` (`LICENSES/GPL-2.0-only.txt`; upstream `COPYING`: `GPL-2.0 WITH Linux-syscall-note`) |
| **Source Archive URL (`tar.gz`)** | https://github.com/sundrams-playground/android_kernel_xiaomi_sdm660_southwest-ng/archive/53e100cb852422ab6d555e83b6b2d7f1b6276448.tar.gz |

### Boundary Verification Against Binary (`prebuilt/Image.gz-dtb`)

* **Included commits confirmed in binary:**
  * `572b43edc4c491bffd3b8de53edc8ade059758dc` (`configs: xiaomi: sdm660: Enable the LED timer trigger`) -> `CONFIG_LEDS_TRIGGER_TIMER=y` in `IKCONFIG`.
  * `53e100cb852422ab6d555e83b6b2d7f1b6276448` (`input: touchscreen: focal_ft8719_e7t: Implement double_tap node`) -> `"Failed to create double_tap"` string present (`2` hits in `Image`).
  * `6241920ce9225c3c84d10d94d9ac360ed79975b4` (`init: Detect tulip and whyred from androidboot.hwdevice`) -> `"Device Setup: tulip=%d, whyred=%d"` present in `Image`.
* **Excluded commits pushed on `2026-12-08` (after the `2026-12-06` build):**
  * `b4d0ad0539fc`, `02d7a5ff9f05` (`novatek,reset-gpio=%d` string absent in `Image`).
  * `7ddaba24adfe` and `2250e0362670` (`CONFIG_UNMAP_KERNEL_AT_EL0` and `CONFIG_HARDEN_BRANCH_PREDICTOR` are both `# ... is not set` in `IKCONFIG`).

---

## 2. Kernel Configuration (`.config` & Defconfigs)

* **Extracted Full Runtime Configuration (`IKCONFIG`, 6,039 lines):** [`prebuilt/Image.gz-dtb.ikconfig`](../prebuilt/Image.gz-dtb.ikconfig)
* **Upstream Defconfig Merge Target (matches `device_xiaomi_bouquet`):**
  `vendor/xiaomi/sdm660_defconfig` + `vendor/xiaomi/whyred.config` + `vendor/xiaomi/tulip.config`
* **Defconfig Comparison Against Extracted `IKCONFIG`:**
  * `tulip.config`: `10 / 10` directives match (`0` diffs).
  * `whyred.config`: `11 / 11` directives match (`0` diffs).
  * `sdm660_defconfig`: `850 / 856` directives match directly (remaining 6 are standard Kconfig dependency/selection expansions: `CONFIG_MODULES=n` excludes `MODVERSIONS`, `CONFIG_IOSCHED_CFQ` absent excludes `CFQ_GROUP_IOSCHED`, `MD_LINEAR`/`CMDLINE_EXTEND` unselected, `IRQ_FORCED_THREADING=y` and `NETFILTER_NETLINK_LOG=y` auto-selected).
* **CIP / Localversion Sources in Tree Root:** `Makefile` (`VERSION = 4`, `PATCHLEVEL = 19`, `SUBLEVEL = 325`, `EXTRAVERSION =`), `localversion-cip` (`-cip136`), `localversion-st` (`-st20`), `CONFIG_LOCALVERSION="-SouthWest-NG-0.23.0"`.

---

## 3. Toolchain Specification

Captured verbatim from `CONFIG_CC_VERSION_TEXT` inside `prebuilt/Image.gz-dtb.ikconfig` and `device_xiaomi_bouquet`:

* **Device Tree Setting:** `TARGET_KERNEL_CLANG_VERSION := r596125`
* **Compiler (`CC`):** `Android (15071444, +pgo, +bolt, +lto, +mlgo, based on r596125) clang version 22.0.2 (https://android.googlesource.com/toolchain/llvm-project de03d430485c884861198b25459851f429cbdbad)` (`CONFIG_CLANG_VERSION=220002`)
* **Linker (`LD`) / Assembler:** `LLD 22.0.2` (`CONFIG_LD_IS_LLD=y`, `CONFIG_AS_IS_LLVM=y`)
* **Optimization / Hardening Flags Active in `.config`:** `CONFIG_LTO_CLANG=y`, `CONFIG_THINLTO=y`, `CONFIG_CFI_CLANG=y`

---

## 4. Downstream Commits Atop `pix106` `0.23.0` (`cff390118b08..53e100cb8524`, 27 commits)

| # | Commit | Author | Subject |
| :--- | :--- | :--- | :--- |
| 1 | `0fc4576162b6` | `BlueTheBoss` | `camera_v2-legacy: Fix out-of-tree includes and vm_fault_t return mismatch` |
| 2 | `302c58dc9357` | `BlueTheBoss` | `tulip: Enable audio Smart PA drivers and bypass tool version check` |
| 3 | `3914fb7b4d74` | `armevox` | `tulip: Port aftermarket touchscreen fixes (Novatek IDs & fts_touch)` |
| 4 | `359910ef212d` | `armevox` | `input: nvt_touch_a: Add hardware reset GPIO support for aftermarket displays` |
| 5 | `de94cb1c1800` | `armevox` | `input: nvt_touch_a: Fix regulator name and cleanup on probe fail` |
| 6 | `2ebbd427a467` | `armevox` | `input: nvt_touch_a: Perform hardware reset cycle on probe` |
| 7 | `724e404c482d` | `pix106` | `Revert "configs: enable CONFIG_SHADOW_CALL_STACK"` |
| 8 | `6b65ac51c2d6` | `Bruno Martins` | `arm64: dts: xiaomi: Remove fstab entries` |
| 9 | `01a8237b8a6b` | `xyz-sundram` | `input: nvt_touch_a: Disable probe-time hardware reset` |
| 10–13 | `c26015a`..`32e8dda` | `xyz-sundram` | `Revert` series for earlier `nvt_touch_a` reset/regulator commits |
| 14 | `2bdf0c58a871` | `xyz-sundram` | `arm64: dts: tulip: Disable unused USB-C analog audio switch pins` |
| 15 | `ddebfe6d788b` | `xyz-sundram` | `input: nvt_touch_a: Add aftermarket panel recovery on tulip` |
| 16–19 | `6c2a041`..`81df5cc` | `Sultan Alsawaf` | `msm: mdss` performance & lock cleanups |
| 20 | `20e781270833` | `Santhosh` | `qcacld-3.0: Force DBS for STA 5 GHz + SAP 2.4 GHz` |
| 21 | `b79d9036b424` | `xyz-sundram` | `platform: xiaomi: Add the whyred board` |
| 22 | `6241bf6dce78` | `duckyduckg` | `arm64: dts: makefile: allow build dtbs for tulip and whyred` |
| 23 | `6241920ce922` | `duckyduckg` | `init: Detect tulip and whyred from androidboot.hwdevice` |
| 24 | `da9fce86c023` | `xyz-sundram` | `input: touchscreen: Build nvt_touch_a and nvt_touch_e7s together` |
| 25 | `88564f111845` | `duckyduckg` | `drivers: video: unify tulip and whyred gesture mode` |
| 26 | `572b43edc4c4` | `xyz-sundram` | `configs: xiaomi: sdm660: Enable the LED timer trigger` |
| 27 | `53e100cb8524` | `xyz-sundram` | `input: touchscreen: focal_ft8719_e7t: Implement double_tap node` |

---

## 5. Build Process, DTB Trimming & Script Licenses

### Reproduction Build Steps (Linux x86_64)

```bash
# 1. Fetch exact identified kernel source commit
git clone https://github.com/sundrams-playground/android_kernel_xiaomi_sdm660_southwest-ng -b bouquet kernel-sdm660
git -C kernel-sdm660 checkout 53e100cb852422ab6d555e83b6b2d7f1b6276448

# 2. Place AOSP clang-r596125 in PATH (from AOSP prebuilts/clang/host/linux-x86/clang-r596125)
export PATH="/path/to/clang-r596125/bin:${PATH}"

# 3. Configure and build Image.gz-dtb
make -C kernel-sdm660 O=out ARCH=arm64 LLVM=1 LLVM_IAS=1 \
  vendor/xiaomi/sdm660_defconfig vendor/xiaomi/whyred.config vendor/xiaomi/tulip.config
make -C kernel-sdm660 -j"$(nproc)" O=out ARCH=arm64 LLVM=1 LLVM_IAS=1 Image.gz-dtb

# 4. Trim appended multi-device DTBs down to tulip E7T (qcom,msm-id 345)
python3 ci/trim_dtb.py kernel-sdm660/out/arch/arm64/boot/Image.gz-dtb 345
```

*(Optionally replace `.config` generation step with `cp prebuilt/Image.gz-dtb.ikconfig kernel-sdm660/out/.config && make -C kernel-sdm660 O=out ARCH=arm64 LLVM=1 LLVM_IAS=1 olddefconfig` to inspect exact effective Kconfig options.)*

### Licenses of All Scripts & Configs Touching `Image.gz-dtb`

| File | Role in Kernel Preparation | License & Attribution |
| :--- | :--- | :--- |
| [`prebuilt/Image.gz-dtb`](../prebuilt/Image.gz-dtb) | Compressed ARM64 kernel + single `E7T` DTB | `GPL-2.0-only` (Linux Kernel Contributors / `pix106` / `xyz-sundram`) |
| [`prebuilt/Image.gz-dtb.ikconfig`](../prebuilt/Image.gz-dtb.ikconfig) | Extracted 6,039-line `.config` (`IKCONFIG`) | `GPL-2.0-only` |
| [`ci/trim_dtb.py`](../ci/trim_dtb.py) | Slices appended DTB list to `msm-id 345` + `E7T`/`tulip`; gzip stream stays untouched | `GPL-3.0-or-later` (`2026 Vektor010`, inline SPDX verified) |
| [`.github/workflows/build_ofox.yml`](../.github/workflows/build_ofox.yml) | Runs `trim_dtb.py 345`, checks SHA-256, `4.19.325-cip136-st20-SouthWest-NG-0.23.0`, single `E7T` DTB | `GPL-3.0-or-later` (`2026 Vektor010` via `REUSE.toml`) |
| [`BoardConfig.mk`](../BoardConfig.mk) | Sets `TARGET_PREBUILT_KERNEL`, pagesize `4096`, offsets, header v0 | `Apache-2.0` (`AOSP`, `TWRP`, `SebaUbuntu`, `OrangeFox`, `Vektor010`) |
| [`ci/apply_ci_patches.py`](../ci/apply_ci_patches.py) | Does **NOT** touch kernel/DTB (references Android 17 kernel only in `credits.txt` UI text) | `LicenseRef-Mixed-Unconfirmed-Fragments` (`PENDING`) |
