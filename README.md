# Redmi K70 Pro (manet) camera for LineageOS 24

Place this repository at `device/xiaomi/manet-camera` next to the manet
device tree. From the Android checkout, run

```sh
cd device/xiaomi/manet-camera
./extract-files.py ~/jiebao/manet-ota_full-OS4.0.2.0.XNMCNXM-user-17.0-2cb390af38
```

The script generates `vendor/xiaomi/manet-camera` with the camera APK,
the manet feature profile and four arm64 libraries. The matching manet
device tree includes the product and SELinux configuration when both
trees are present. Run `./setup-makefiles.py` to regenerate build files
from previously extracted blobs.

## Compatibility

The patches target MiuiCamera 6.7.000620.4 (670006204). They select
Android runtime permissions when Security Center is missing, set the
camera client name in both request builders and the MIVI receiver, and
skip the LUT write probe when MiSys is absent. MIVI registers its cloud observer
only when Android can resolve the HyperOS CloudSettings provider.

The build signs MiuiCamera with the platform certificate and assigns
a dedicated SELinux domain.

On a firmware update, recheck the smali targets and both JNI calls to
`lockImageFromBuffer`. OS4 passes a final false argument that the
LineageOS 24 library omits. Keep ELF checks enabled.

The existing manet provider and camera HAL supply the sensor metadata.
Test first launch, lens switching, photo delivery, RAW and video recording
on hardware before release.

Based on [neokoni's houji-camera tree](https://github.com/neokoni/android_device_xiaomi_houji-camera/tree/0d33641)
and CN MrLin's capture request patches.
