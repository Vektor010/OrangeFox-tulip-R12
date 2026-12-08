# Third-Party Notices, Provenance Audit & Open Compliance Gaps

`Vektor010/OrangeFox-tulip-R12` uses a **multi-license (REUSE v3.3)** structure. Each component retains its own license and audit status; no single license covers the whole repository.

---

## 1. Upstream Open-Source Projects & Confirmed Attributions

### OrangeFox Recovery (`fox_16.0`) & TWRP
- **Upstream Repository:** [gitlab.com/OrangeFox](https://gitlab.com/OrangeFox) (`bootable/recovery`, `vendor/recovery`)
- **Upstream License:** **`GPL-3.0-or-later`** ([`LICENSES/GPL-3.0-or-later.txt`](LICENSES/GPL-3.0-or-later.txt))
- **TeamWin Recovery Project (`TWRP`):** Recovery base and product config (`vendor/twrp/config/common.mk` via `twrp_tulip.mk`) (`GPL-3.0-or-later` / `Apache-2.0`).

### Restored Upstream Attributions (`ofox-bouquet-main` Lineage)
*(Attributed strictly where verified in upstream file headers and `.patch` commit history — `Vektor010` does NOT claim authorship of upstream work.)*
- **`The Android Open Source Project (AOSP)`, `TWRP`, `SebaUbuntu`, `The OrangeFox Recovery Project` (`Apache-2.0`):** Restored upstream copyright notices (`2016`/`2020 AOSP`, `2020 TWRP`, `2020 SebaUbuntu`, `2019–2023 OrangeFox`) alongside `2026 Vektor010` inside `Android.mk`, `AndroidProducts.mk`, `BoardConfig.mk`, and `twrp_tulip.mk`. (`Android.bp`, `fox_tulip.mk`, and `vendorsetup.sh` also carry `Apache-2.0`; note `vendorsetup.sh` uses standard OrangeFox `fox_get_target_device()` shell boilerplate without an `ofox-bouquet-main` counterpart.)
- **`The OrangeFox Recovery Project` (`GPL-3.0-or-later`):** Restored `Copyright (C) 2019-2022 The OrangeFox Recovery Project` alongside `Copyright (C) 2026 Vektor010` and an inline `GPL-3.0-or-later` SPDX tag on `device.mk`, matching upstream `ofox-bouquet-main/device.mk`.
- **`The Linux Foundation` & `The OrangeFox Recovery Project` (`BSD-3-Clause`):** Restored full BSD-3-Clause license notices and inline `BSD-3-Clause` SPDX tags ([`LICENSES/BSD-3-Clause.txt`](LICENSES/BSD-3-Clause.txt)):
  - `recovery/root/init.recovery.qcom.rc`: `Copyright (c) 2017-2018, The Linux Foundation. All rights reserved.` + `2026 Vektor010` (`20` shared lines with upstream).
  - `recovery/root/init.recovery.usb.rc`: `Copyright (c) 2011-2016, The Linux Foundation. All rights reserved.` + `2019-2022 The OrangeFox Recovery Project` + `2026 Vektor010` (`26` shared non-comment gadget lines with upstream).
- **`xyz-sundram <sundaramxd@outlook.com>` (`2026`, License `PENDING`):** Confirmed Git commit author of all three decryption patches in `ofox-bouquet-main/patches/` (`bootable-recovery.patch`, `device-qcom-twrp-common.patch`, `system-vold.patch`), ported to `fox_16.0` inside `patch_fbe_decryption_tulip` of [`ci/apply_ci_patches.py`](ci/apply_ci_patches.py). Those `.patch` files had no explicit SPDX/license headers (`ofox-bouquet-main` carried no `LICENSE` file).
- **`pix106`:** Upstream author cited in `ofox-bouquet-main/PROVENANCE.txt` (`fox_12.1-4.19-dynamic` `lavender`) for the bundled QTI crypto blobs and `recovery/root/system/etc/vintf/` baseline.

---

## 2. Configs & CI Patch Files With Unconfirmed Licenses (`UNKNOWN` / `PENDING`)

- **`recovery.fstab`, `system.prop`, `recovery/root/system/etc/twrp.flags`, `recovery/root/system/etc/vintf/{manifest,compatibility_matrix}.xml`:**
  Carry **`LicenseRef-Unconfirmed-Upstream`** (`UNKNOWN`) because they contain no inline `SPDX` / `Copyright` tags and `ofox-bouquet-main` carried no `LICENSE` file. **Apache-2.0 is NOT assumed automatically.**
- **`ci/apply_ci_patches.py` (Status: `PENDING`):**
  Marked **`LicenseRef-Mixed-Unconfirmed-Fragments`** because it combines `Vektor010` CI wrapper code (`GPL-3.0-or-later`) with `xyz-sundram`'s FBEv2 patch fragments whose source `.patch` bundle had no declared license or explicit redistribution permission.

---

## 3. Prebuilt Linux Kernel (`prebuilt/Image.gz-dtb`) — Source Identified (`GPL-2.0-only`)

- **Binary & Config:** `prebuilt/Image.gz-dtb` (`19,428,196` bytes, SHA-256 `e42112af59ffccf1f5aaac02204dafdae5283274eedc8baef86c03db35edc986`) and extracted 6,039-line config [`prebuilt/Image.gz-dtb.ikconfig`](prebuilt/Image.gz-dtb.ikconfig)
- **Version String & Build Info:** `Linux version 4.19.325-cip136-st20-SouthWest-NG-0.23.0 (build-user@build-host)` (`#1 SMP PREEMPT Sun Dec 6 16:03:59 UTC 2026`, `InfinityX` ROM build)
- **Kernel License:** **`GPL-2.0-only`** ([`LICENSES/GPL-2.0-only.txt`](LICENSES/GPL-2.0-only.txt), `COPYING`: `GPL-2.0 WITH Linux-syscall-note`). **Applies only to the kernel artifacts, NOT repo-wide.**
- **Identified Upstream Source:**
  - **Repository & Branch:** [`sundrams-playground/android_kernel_xiaomi_sdm660_southwest-ng`](https://github.com/sundrams-playground/android_kernel_xiaomi_sdm660_southwest-ng) (`bouquet`)
  - **Commit & Author:** `53e100cb852422ab6d555e83b6b2d7f1b6276448` (`2026-11-20T04:37:26Z`, `xyz-sundram <sundaramxd@outlook.com>`)
  - **Upstream Base:** [`pix106/android_kernel_xiaomi_sdm660_southwest-ng`](https://github.com/pix106/android_kernel_xiaomi_sdm660_southwest-ng/tree/0.23.0) (`0.23.0`, `cff390118b0803a60f332bf0f39ab0289bbb0195`, 27 downstream commits)
  - **Config & Toolchain:** `vendor/xiaomi/sdm660_defconfig` + `whyred.config` + `tulip.config`; AOSP Clang `22.0.2` (`r596125`) + `LLD 22.0.2` (`ThinLTO` + `CFI`)
  - **DTB Trimming & Scripts (`ci/trim_dtb.py`, `build_ofox.yml`, `BoardConfig.mk`):** [`ci/trim_dtb.py`](ci/trim_dtb.py) (`GPL-3.0-or-later`, `2026 Vektor010`) and `.github/workflows/build_ofox.yml` (`GPL-3.0-or-later`) slice the appended DTB tail to `tulip` `E7T` (`qcom,msm-id 345`) without modifying the gzip kernel stream; [`BoardConfig.mk`](BoardConfig.mk) (`Apache-2.0`) defines boot image offsets and `TARGET_PREBUILT_KERNEL`. Full details are documented in [`docs/KERNEL_SOURCE.md`](docs/KERNEL_SOURCE.md).
- **Remaining Gaps (`PENDING`):**
  1. **Byte-for-byte reproducibility is NOT verified** (a control build on `53e100cb852422ab6d555e83b6b2d7f1b6276448` could not run locally on Windows without WSL/Linux/Clang `r596125`, and 16 days separate the commit from the `Dec 6` ROM build).
  2. **GPL-2.0 Section 3 release compliance remains `PENDING`** until the full source archive (`53e100cb852422ab6d555e83b6b2d7f1b6276448.tar.gz`) + config/scripts kit are attached/mirrored directly with any binary release.

---

## 4. Proprietary Vendor Blobs (`recovery/root/`) — Status: `PENDING` (NO Redistribution Permission)

> **CRITICAL LEGAL NOTICE:** All 29 ELF binaries and 2 vendor VINTF manifests (31 files total) below carry **`LicenseRef-Proprietary-Qualcomm-Xiaomi`**. Recording their filenames and origin in `REUSE.toml` or `THIRD_PARTY_NOTICES.md` **is NOT a redistribution license and does NOT authorize redistribution**. `GPL-3.0-or-later` and `Apache-2.0` do **NOT** apply.

- **System crypto HAL daemons & libs (5 files):**
  - `recovery/root/system/bin/qseecomd` (`16,504` B — SHA-256 identical to `ofox-bouquet-main`)
  - `recovery/root/system/bin/android.hardware.keymaster@3.0-service` (`68,336` B — identical to `*-qti` in `ofox-bouquet-main`)
  - `recovery/root/system/bin/android.hardware.gatekeeper@1.0-service` (`68,344` B — identical to `*-qti` in `ofox-bouquet-main`)
  - `recovery/root/system/lib64/libcryptfs_hw.so` (`11,200` B)
  - `recovery/root/system/lib64/vendor.qti.hardware.cryptfshw@1.0.so` (`93,256` B)
- **Vendor QSEE / Keymaster / Gatekeeper / DRM / RPMB / SSD / Display / TUI shared libraries (24 files under `recovery/root/vendor/lib64/`):**
  - `android.hardware.gatekeeper@1.0-impl-qti.so`, `android.hardware.keymaster@3.0.so`, `hw/android.hardware.gatekeeper@1.0-impl-qti.so`, `hw/android.hardware.keymaster@3.0-impl-qti.so`
  - `libdiag.so`, `libdrm.so`, `libdrmfs.so`, `libdrmtime.so`, `libGPreqcancel.so`, `libGPreqcancel_svc.so`, `libhwbinder.so`, `libkeymasterdeviceutils.so`, `libops.so`, `libqisl.so`, `libQSEEComAPI.so`, `librpmb.so`, `libsecureui.so`, `libsecureui_svcsock.so`, `libspl.so`, `libssd.so`, `libStDrvInt.so`, `libtime_genoff.so`, `vendor.display.config@1.0.so`, `vendor.qti.hardware.tui_comm@1.0.so`
- **Vendor VINTF XMLs (2 files under `recovery/root/vendor/etc/vintf/`):**
  - `compatibility_matrix.xml` (`2,532` B), `manifest.xml` (`36,645` B — declares `com.qualcomm.*` and `vendor.xiaomi.*` interfaces)

---

## 5. Documentation & Branding Graphics (`CC-BY-4.0` vs Third-Party Marks)

- **Strictly Original Works Under `CC-BY-4.0` ([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)):**
  - `README.md`, `README.ru.md`, `docs/TECHNICAL.md`, `docs/TECHNICAL.ru.md`, `docs/KERNEL_SOURCE.md`, `THIRD_PARTY_NOTICES.md`, `LICENSE`, `REUSE.toml`
  - `assets/branding/cyber_60fps_divider.svg`, `assets/branding/fbev2_chain_en.svg`, `assets/branding/fbev2_chain_ru.svg`
- **Excluded From `CC-BY-4.0`:**
  - `assets/branding/hero_orangefox_r12.jpg` (`LicenseRef-Vektor010-Branding-With-ThirdParty-Marks`): AI-generated promotional banner incorporating stylized **OrangeFox** mascot/brand themes and **Xiaomi** device imagery; third-party trademarks/logos belong strictly to their respective owners and are NOT relicensed.
  - `assets/branding/maintainer.png` (`LicenseRef-Maintainer-Portrait-Reserved`): personal avatar photo of `Skylake159` (`Vektor010`), reserved and excluded from open reuse.

---

## 6. Public Release Readiness Summary

| Category | Status | Public Release Action |
| :--- | :--- | :--- |
| CI workflow, `ci/trim_dtb.py`, `device.mk` (`GPL-3.0-or-later`), `Android*.mk`/`BoardConfig.mk`/`twrp_tulip.mk` (`Apache-2.0`), `init.recovery.{qcom,usb}.rc` (`BSD-3-Clause`), original `README*.md`/`docs/`/`*.svg` (`CC-BY-4.0`) | Cleared (restored upstream copyrights) | **Safe to publish publicly** |
| `fox_tulip.mk`, `vendorsetup.sh`, unheadered configs (`recovery.fstab`, `system.prop`, `twrp.flags`, `system/etc/vintf/*`), `hero_orangefox_r12.jpg` | Needs upstream header confirmation / brand permission | **Confirm upstream notices before relying on open redistribution** |
| `ci/apply_ci_patches.py` (`xyz-sundram` FBEv2 fragments) | **`PENDING`** (unconfirmed license/permission) | **Request license clarification / permission from `xyz-sundram`, or isolate/reimplement before release** |
| `prebuilt/Image.gz-dtb` & `prebuilt/Image.gz-dtb.ikconfig` (`GPL-2.0-only`) | **Source identified** (`bouquet@53e100cb8524`) · Reproducibility **`NOT TESTED`** · Release archive **`PENDING`** | **Attach full source tarball + `.config` + `trim_dtb.py` notice alongside releases (and optionally run control build on Linux) before public binary release** |
| `recovery/root/` 29 QTI/Xiaomi ELF binaries & 2 vendor VINTF files (`LicenseRef-Proprietary-Qualcomm-Xiaomi`), `maintainer.png` | **`PENDING`** / Restricted (no redistribution rights) | **Exclude proprietary blobs from public repository / releases unless extracted at build/user end or authorized** |
