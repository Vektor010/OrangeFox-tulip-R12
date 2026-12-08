#
# Copyright (C) 2026 Vektor010 / OrangeFox Recovery Project
# SPDX-License-Identifier: Apache-2.0
#
# OrangeFox R12.0 build variables for Redmi Note 6 Pro (tulip, non-A/B retrofit dynamic)
#

FOX_VANILLA_BUILD := 1
OF_MAINTAINER := Skylake159
TARGET_DEVICE_ALT := tulip,tulip_global,twolip
FOX_RECOVERY_INSTALL_PARTITION := /dev/block/bootdevice/by-name/recovery
FOX_RECOVERY_SYSTEM_PARTITION := /dev/block/mapper/system
FOX_RECOVERY_VENDOR_PARTITION := /dev/block/mapper/vendor

# Clean feature set tuned to stay inside tulip's <=32 MiB compressed ramdisk limit
FOX_DELETE_AROMAFM := 1
FOX_DELETE_INITD_ADDON := 1
FOX_ENABLE_APP_MANAGER := 0
FOX_USE_BASH_SHELL := 1
FOX_ASH_IS_BASH := 1
FOX_USE_SED_BINARY := 1
FOX_USE_TAR_BINARY := 1
FOX_USE_XZ_UTILS := 1
FOX_USE_GREP_BINARY := 1
FOX_USE_UNZIP_BINARY := 1
FOX_USE_LZ4_BINARY := 1
FOX_USE_ZSTD_BINARY := 1
FOX_REPLACE_TOOLBOX_GETPROP := 1

# Display geometry, touch wake & hardware fixes for tulip (1080x2280 NVT-ts)
OF_SCREEN_H := 2280
OF_STATUS_H := 80
OF_STATUS_INDENT_LEFT := 48
OF_STATUS_INDENT_RIGHT := 48
OF_HIDE_NOTCH := 1
OF_CLOCK_POS := 1
OF_ALLOW_DISABLE_NAVBAR := 0
OF_OPTIONS_LIST_NUM := 9
OF_USE_GREEN_LED := 0
OF_USE_LEGACY_BATTERY_SERVICES := 1
FOX_NO_BLANK_DT2W := 1
OF_FLASHLIGHT_ENABLE := 1
OF_FL_PATH1 := /sys/class/leds/led:torch_0
OF_FL_PATH2 := /sys/class/leds/led:switch_0

# Retrofit dynamic partitions, F2FS formatting & no-encryption compatibility
OF_ENABLE_ALL_PARTITION_TOOLS := 1
OF_USE_DMCTL := 1
OF_UNBIND_SDCARD_F2FS := 1
OF_WIPE_METADATA_AFTER_DATAFORMAT := 1
OF_FORCE_DATA_FORMAT_F2FS := 1
OF_FORCE_CASEFOLDING := 1
OF_IGNORE_LOGICAL_MOUNT_ERRORS := 1
OF_NO_TREBLE_COMPATIBILITY_CHECK := 1
OF_NO_MIUI_PATCH_WARNING := 1
OF_NO_ADDITIONAL_MIUI_PROPS_CHECK := 1
OF_DISABLE_MIUI_OTA_BY_DEFAULT := 1
OF_SKIP_DECRYPTED_ADOPTED_STORAGE := 1
OF_FIX_DECRYPTION_ON_DATA_MEDIA := 1
OF_QUICK_BACKUP_LIST := /boot;/data;/cache;

# Default: skip FBE password wall so recovery never blocks on A17/unencrypted devices
OF_SKIP_FBE_DECRYPTION ?= 1
