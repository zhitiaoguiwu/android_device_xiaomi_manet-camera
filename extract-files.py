#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
# SPDX-License-Identifier: Apache-2.0

import os

from extract_utils.fixups_blob import blob_fixup
from extract_utils.main import ExtractUtils, ExtractUtilsModule

# Both OS4 arm64 JNI callers pass false in w5. LineageOS 24 exports
# the same lockImageFromBuffer overload without the trailing bool.
LOCK_IMAGE = (
    b'_ZN7android19lockImageFromBufferENS_2spINS_13GraphicBufferEEE'
    b'jRKNS_4RectEiPNS_11CpuConsumer12LockedBufferE'
)


def system_campostproc(lib: str, partition: str, *args, **kwargs):
    return f'{lib}_system' if partition == 'system' else None


module = ExtractUtilsModule(
    'manet-camera',
    'xiaomi',
    namespace_imports=[
        'device/xiaomi/manet',
        'vendor/xiaomi/manet',
        'vendor/xiaomi/sm8650-common',
    ],
    blob_fixups={
        'system/priv-app/MiuiCamera/MiuiCamera.apk': blob_fixup()
        .apktool_patch('patches'),
        (
            'system/lib64/libcamera_algoup_jni.xiaomi.so',
            'system/lib64/libcamera_mianode_jni.xiaomi.so',
        ): blob_fixup()
        .binary_regex_replace(LOCK_IMAGE + b'b\0', LOCK_IMAGE + b'\0\0'),
        # HIDL transport is part of libhidlbase on AOSP.
        'system/lib64/libmicampostproc_client.so': blob_fixup()
        .remove_needed('libhidltransport.so'),
    },
    lib_fixups={
        'vendor.xiaomi.hardware.campostproc@1.0': system_campostproc,
    },
    check_elf=True,
)


if __name__ == '__main__':
    # Cap Apktool parallelism when assembling the camera DEX files.
    os.environ.setdefault('JAVA_TOOL_OPTIONS', '-Xmx4g -XX:ActiveProcessorCount=2')
    ExtractUtils.device(module).run()
