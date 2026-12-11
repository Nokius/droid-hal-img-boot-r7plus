#!/bin/sh
# mkbootimg wrapper: build the image, then fail if it does not fit the
# 32 MiB boot/recovery partitions (mmcblk0p22/p23, 65536 sectors).
# Usage: sh r7plus-mkbootimg.sh <mkbootimg args> --output <image>
set -e
MAX=33554432
for OUT; do :; done
mkbootimg "$@"
SIZE=$(stat -c %s "$OUT")
echo "r7plus-mkbootimg: $OUT is $SIZE bytes (limit $MAX)"
if [ "$SIZE" -gt "$MAX" ]; then
    echo "r7plus-mkbootimg: ERROR: $OUT does not fit the 32 MiB partition" >&2
    rm -f "$OUT"
    exit 1
fi
