#
# Copyright (C) 2026 Vektor010 / OrangeFox Recovery Project
# SPDX-License-Identifier: Apache-2.0
#

FDEVICE="tulip"

fox_get_target_device() {
    local chkdev
    chkdev=$(echo "$BASH_SOURCE" | grep -w "$FDEVICE")
    if [ -n "$chkdev" ]; then
        FOX_BUILD_DEVICE="$FDEVICE"
    else
        chkdev=$(set | grep BASH_ARGV | grep -w "$FDEVICE")
        [ -n "$chkdev" ] && FOX_BUILD_DEVICE="$FDEVICE"
    fi
}

if [ -z "$1" ] && [ -z "$FOX_BUILD_DEVICE" ]; then
    fox_get_target_device
fi

if [ "$1" = "$FDEVICE" ] || [ "$FOX_BUILD_DEVICE" = "$FDEVICE" ]; then
    export LC_ALL="C.UTF-8"
    export ALLOW_MISSING_DEPENDENCIES=true
    export FOX_VANILLA_BUILD=1
    export OF_MAINTAINER="Skylake159"
    export FOX_NO_BLANK_DT2W=1
    export TARGET_DEVICE_ALT="tulip,tulip_global,twolip"
    export FOX_RECOVERY_INSTALL_PARTITION="/dev/block/bootdevice/by-name/recovery"
    export FOX_RECOVERY_SYSTEM_PARTITION="/dev/block/mapper/system"
    export FOX_RECOVERY_VENDOR_PARTITION="/dev/block/mapper/vendor"
    export FOX_DELETE_AROMAFM=1
    export FOX_DELETE_INITD_ADDON=1
    export FOX_ENABLE_APP_MANAGER=0
    export FOX_USE_BASH_SHELL=1
    export FOX_ASH_IS_BASH=1
    export FOX_USE_SED_BINARY=1
    export FOX_USE_TAR_BINARY=1
    export FOX_USE_XZ_UTILS=1
    export FOX_USE_GREP_BINARY=1
    export FOX_USE_UNZIP_BINARY=1
    export FOX_USE_LZ4_BINARY=1
    export FOX_USE_ZSTD_BINARY=1
    export FOX_REPLACE_TOOLBOX_GETPROP=1

    export OF_SCREEN_H=2280
    export OF_STATUS_H=80
    export OF_STATUS_INDENT_LEFT=48
    export OF_STATUS_INDENT_RIGHT=48
    export OF_HIDE_NOTCH=1
    export OF_CLOCK_POS=1
    export OF_ALLOW_DISABLE_NAVBAR=0
    export OF_USE_GREEN_LED=0

    export OF_ENABLE_ALL_PARTITION_TOOLS=1
    export OF_USE_DMCTL=1
    export OF_UNBIND_SDCARD_F2FS=1
    export OF_WIPE_METADATA_AFTER_DATAFORMAT=1
    export OF_FORCE_CASEFOLDING=1
    export OF_IGNORE_LOGICAL_MOUNT_ERRORS=1
    export OF_NO_TREBLE_COMPATIBILITY_CHECK=1
    export OF_NO_MIUI_PATCH_WARNING=1
    export OF_DISABLE_MIUI_OTA_BY_DEFAULT=1
    export OF_SKIP_DECRYPTED_ADOPTED_STORAGE=1
    export OF_FIX_DECRYPTION_ON_DATA_MEDIA=1
    export OF_SKIP_FBE_DECRYPTION="${OF_SKIP_FBE_DECRYPTION:-1}"
    export OF_QUICK_BACKUP_LIST="/boot;/data;/cache;"

    if [ -n "$FOX_BUILD_LOG_FILE" ] && [ -f "$FOX_BUILD_LOG_FILE" ]; then
        export | grep "FOX" >> "$FOX_BUILD_LOG_FILE"
        export | grep "OF_" >> "$FOX_BUILD_LOG_FILE"
        export | grep "TARGET_" >> "$FOX_BUILD_LOG_FILE"
        export | grep "TW_" >> "$FOX_BUILD_LOG_FILE"
    fi
else
    if [ -z "$FOX_BUILD_DEVICE" ] && [ -z "$BASH_SOURCE" ]; then
        echo "I: This script requires bash. Not processing $FDEVICE $(basename "$0")"
    fi
fi
