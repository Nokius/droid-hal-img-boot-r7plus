%define device r7plus

# Values from device/oppo/msm8939-common/BoardConfigCommon.mk and
# device/oppo/r7plus/BoardConfig.mk (same header as the Android-built
# hybris-boot.img). The kernel is Image-dtb (appended DT), so no --dt.
# The wrapper refuses images larger than the 32 MiB boot partition.
%define mkbootimg_cmd sh r7plus-mkbootimg.sh --kernel %{kernel} --ramdisk %{initrd} --base 0x80000000 --pagesize 2048 --tags_offset 0x00000100 --ramdisk_offset 0x01000000 --os_version 7.1.2 --os_patch_level 2017-09-05 --cmdline "console=none androidboot.hardware=qcom msm_rtb.filter=0x237 ehci-hcd.park=3 androidboot.bootdevice=7824900.sdhci lpm_levels.sleep_disabled=1 selinux=0 audit=0" --output

# userdata (mmcblk0p37, 24 GiB) is the LVM PV, VG "sailfish", LVs root + home
%define root_part_label userdata
%define lvm_root_size 6000

%define display_brightness_path /sys/class/leds/lcd-backlight/brightness
%define display_brightness 100
%define battery_capacity_file /sys/class/power_supply/battery/capacity

# hybris-14.1 mkbootimg (droid-hal-r7plus-tools) is a python script
BuildRequires:  python

%include initrd/droid-hal-device-img-boot.inc
