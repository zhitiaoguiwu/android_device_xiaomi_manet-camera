# SPDX-License-Identifier: Apache-2.0

MANET_CAMERA_PATH := device/xiaomi/manet-camera

$(call inherit-product, vendor/xiaomi/manet-camera/manet-camera-vendor.mk)

PRODUCT_COPY_FILES += \
    $(MANET_CAMERA_PATH)/configs/miuicamera-sysconfig.xml:$(TARGET_COPY_OUT_SYSTEM)/etc/sysconfig/miuicamera-sysconfig.xml \
    $(MANET_CAMERA_PATH)/configs/privapp-permissions-miuicamera.xml:$(TARGET_COPY_OUT_SYSTEM)/etc/permissions/privapp-permissions-miuicamera.xml \
    $(MANET_CAMERA_PATH)/configs/public.libraries-xiaomi.txt:$(TARGET_COPY_OUT_SYSTEM)/etc/public.libraries-xiaomi.txt

PRODUCT_PRODUCT_PROPERTIES += \
    hypercamera.disable_app_default_config=true \
    ro.miui.notch=1 \
    ro.miui.ui.version.code=816 \
    ro.miui.ui.version.name=V816 \
    ro.product.mod_device=manet

PRODUCT_VENDOR_PROPERTIES += \
    vendor.camera.support.mivi=true \
    persist.vendor.camera.privapp.list=com.android.camera,org.lineageos.aperture
