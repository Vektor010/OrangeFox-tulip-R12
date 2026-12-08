#
# Copyright (C) 2020 The Android Open Source Project
# Copyright (C) 2020 The TWRP Open Source Project
# Copyright (C) 2020 SebaUbuntu's TWRP device tree generator
# Copyright (C) 2019-2023 The OrangeFox Recovery Project
# Copyright (C) 2026 Vektor010
# SPDX-License-Identifier: Apache-2.0
#
# Xiaomi Redmi Note 6 Pro (tulip) - OrangeFox R12.0 (fox_16.0)
#

PRODUCT_RELEASE_NAME := tulip

DEVICE_PATH := device/xiaomi/$(PRODUCT_RELEASE_NAME)

# Inherit from common AOSP config
$(call inherit-product, $(SRC_TARGET_DIR)/product/base.mk)
$(call inherit-product, $(SRC_TARGET_DIR)/product/core_64_bit.mk)
$(call inherit-product, $(SRC_TARGET_DIR)/product/emulated_storage.mk)

# Inherit common TWRP/OrangeFox product configuration
$(call inherit-product, vendor/twrp/config/common.mk)

# Inherit device hardware configuration
$(call inherit-product, $(DEVICE_PATH)/device.mk)

# Device identifiers (fixed from legacy whyred "Redmi Note 5 Pro" string)
PRODUCT_DEVICE := $(PRODUCT_RELEASE_NAME)
PRODUCT_NAME := twrp_$(PRODUCT_RELEASE_NAME)
PRODUCT_BRAND := Xiaomi
PRODUCT_MODEL := Redmi Note 6 Pro
PRODUCT_MANUFACTURER := Xiaomi

PRODUCT_BUILD_PROP_OVERRIDES += \
    PRIVATE_BUILD_DESC="tulip-user 9 PKQ1.180904.001 V12.0.1.0.PEKMIXM release-keys"

BUILD_FINGERPRINT := Xiaomi/tulip/tulip:9/PKQ1.180904.001/V12.0.1.0.PEKMIXM:user/release-keys
