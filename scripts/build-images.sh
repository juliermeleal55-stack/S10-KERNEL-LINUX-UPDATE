#!/bin/sh
# Build the direct-boot test images for SM-G975F. Nothing is flashed.
# Input : $1 = clean Linux 6.1.y git checkout (its working tree IS modified)
#         $2 = build output directory
#         $3 = directory with boot.img, dtb.img, dtbo.img from the phone
# Needs : what check-patches.sh needs, plus clang, ld.lld and python3.
set -eu
[ $# -eq 3 ] || { echo "usage: $0 <linux-6.1-tree> <out-dir> <stock-images>" >&2; exit 2; }
repo=$(cd "$(dirname "$0")/.." && pwd)
tree=$(cd "$1" && pwd)
mkdir -p "$2"
out=$(cd "$2" && pwd)
stock=$(cd "$3" && pwd)

# applies the patches and compile-tests them
sh "$repo/scripts/check-patches.sh" "$tree" "$out"
sh "$repo/initramfs/build.sh"
cpio=$repo/initramfs/out/initramfs.cpio

m() { make -C "$tree" O="$out" ARCH=arm64 CROSS_COMPILE="${CROSS_COMPILE:-aarch64-linux-gnu-}" "$@"; }
m defconfig
# android-*.config are the upstream Android requirements shipped with 6.1
(cd "$out" && ARCH=arm64 "$tree/scripts/kconfig/merge_config.sh" -m -O "$out" .config \
    "$tree/kernel/configs/android-base.config" \
    "$tree/kernel/configs/android-recommended.config" \
    "$repo/configs/beyond2lte-test.config")
"$tree/scripts/config" --file "$out/.config" --set-str INITRAMFS_SOURCE "$cpio"
m olddefconfig
m -j"$(nproc)" Image exynos/exynos9820-beyond2lte.dtb

python3 -I "$repo/scripts/make-images.py" --stock "$stock" \
    --image "$out/arch/arm64/boot/Image" \
    --dtb "$out/arch/arm64/boot/dts/exynos/exynos9820-beyond2lte.dtb" \
    --ramdisk "$cpio.gz" --dtc "$out/scripts/dtc/dtc" --out "$out/images"
