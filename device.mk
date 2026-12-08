#
#	This file is part of the OrangeFox Recovery Project
#	Copyright (C) 2019-2022 The OrangeFox Recovery Project
#	Copyright (C) 2026 Vektor010
#
#	OrangeFox is free software: you can redistribute it and/or modify
#	it under the terms of the GNU General Public License as published by
#	the Free Software Foundation, either version 3 of the License, or
#	any later version.
#
#	OrangeFox is distributed in the hope that it will be useful,
#	but WITHOUT ANY WARRANTY; without even the implied warranty of
#	MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#	GNU General Public License for more details.
#
#	This software is released under GPL version 3 or any later version.
#	See <http://www.gnu.org/licenses/>.
#
#	Please maintain this if you use this script or any part of it
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

DEVICE_PATH := device/xiaomi/tulip

PRODUCT_CHECK_PREBUILT_MAX_PAGE_SIZE := false

# tulip launched with Android 8.1 (API 27). Required on AOSP 16+ so retrofit
# dynamic partitions are accepted by build validation.
PRODUCT_SHIPPING_API_LEVEL := 27

# Non-A/B device: disable A/B updater flags so AOSP 16+ does not inject
# update_engine_sideload / bootctl / slot suffixes into dynamic mapper paths.
AB_OTA_UPDATER := false
PRODUCT_OTA_ENFORCE_VINTF_KERNEL_REQUIREMENTS := false

# Retrofit Dynamic Partitions
PRODUCT_USE_DYNAMIC_PARTITIONS := true
PRODUCT_RETROFIT_DYNAMIC_PARTITIONS := true

# F2FS maintenance utilities
PRODUCT_PACKAGES += \
    check_f2fs \
    checkpoint_gc \
    f2fs_io \
    sg_write_buffer

# Qualcomm FBE / Crypto modules
PRODUCT_PACKAGES += \
    qcom_decrypt \
    qcom_decrypt_fbe

PRODUCT_COPY_FILES += \
    system/core/libprocessgroup/profiles/task_profiles.json:recovery/root/system/etc/task_profiles.json

PRODUCT_SOONG_NAMESPACES += \
    $(DEVICE_PATH)

PRODUCT_VENDOR_PROPERTIES += \
    ro.hardware.egl=adreno

PRODUCT_DEFAULT_PROPERTY_OVERRIDES += \
    ro.secure=1 \
    ro.adb.secure=0 \
    ro.allow.mock.location=0 \
    ro.hardware.keystore=sdm660 \
    ro.hardware.gatekeeper=sdm660
