# droid-hal-img-boot-r7plus

Boot image for Sailfish OS on the OPPO R7 Plus (r7plus, msm8939), built with
[hybris-initrd](https://github.com/mer-hybris/hybris-initrd) for the LVM layout:
`userdata` is one LVM PV, VG `sailfish`, LVs `root` (6000 MiB after first boot) and `home` (the rest).

- `rpm/droid-hal-r7plus-img-boot.spec`: device values, includes `initrd/droid-hal-device-img-boot.inc`.
- `r7plus-mkbootimg.sh`: mkbootimg wrapper that fails if the image exceeds the 32 MiB boot partition.
- `initrd-r7plus/normal-init`: hands over to droid-hal's `/init-debug` (RNDIS 192.168.2.15, telnet 2323)
  unless `/init_disable_telnet` exists in the rootfs.

Packages: `droid-hal-r7plus-img-boot` (`/boot/hybris-boot.img`, flashed by a oneshot on upgrades) and
`droid-hal-r7plus-img-recovery` (`/boot/hybris-recovery.img`, Jolla recovery). Do **not** install the
recovery package on the device: its upgrade oneshot would overwrite TWRP in `recovery`.

Build (Platform SDK, after droid-hal and droid-config):

    git submodule update --init
    rpm/dhd/helpers/build_packages.sh --build=hybris/mw/droid-hal-img-boot-r7plus
