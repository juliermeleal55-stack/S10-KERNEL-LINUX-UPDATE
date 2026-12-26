#!/bin/sh
# Apply patches/*.patch to a Linux 6.1 tree and compile the touched drivers.
# Input : $1 = clean Linux 6.1.y git checkout (its working tree IS modified)
#         $2 = build output directory (default: $1/../out-s10)
# Needs : git, make, flex, bison, bc, libssl-dev, aarch64-linux-gnu-gcc
# Proves: the patches apply and the objects compile. It does not link a
#         kernel and says nothing about behaviour on hardware.
set -eu
[ $# -ge 1 ] || { echo "usage: $0 <linux-6.1-tree> [out-dir]" >&2; exit 2; }
repo=$(cd "$(dirname "$0")/.." && pwd)
tree=$(cd "$1" && pwd)
out=${2:-$tree/../out-s10}
mkdir -p "$out"
out=$(cd "$out" && pwd)

[ -z "$(git -C "$tree" status --porcelain)" ] || { echo "tree is not clean: $tree" >&2; exit 1; }
for p in "$repo"/patches/*.patch; do
    echo "apply $(basename "$p")"
    git -C "$tree" apply --whitespace=error "$p"
done

m() { make -C "$tree" O="$out" ARCH=arm64 CROSS_COMPILE="${CROSS_COMPILE:-aarch64-linux-gnu-}" "$@"; }
m defconfig   # generic arm64 config, only for compile testing; not a device config
"$tree"/scripts/config --file "$out"/.config -e MAILBOX -e EXYNOS_MBOX \
    -e EXYNOS_ACPM_PROTOCOL -e EXYNOS_ACPM_CLK \
    -e EXYNOS_ACPM_THERMAL \
    -e POWER_RESET -e POWER_RESET_SYSCON -e REBOOT_MODE -e SYSCON_REBOOT_MODE \
    -e PSTORE -e PSTORE_RAM -e PSTORE_CONSOLE \
    -e FB -e FB_SIMPLE -e FRAMEBUFFER_CONSOLE -e KEYBOARD_GPIO \
    -e MFD_S2MPS19_ACPM -e REGULATOR_S2MPS19 -e I2C_EXYNOS5
m olddefconfig
m -j"$(nproc)" W=1 drivers/pinctrl/samsung/ drivers/clk/samsung/ \
    drivers/mailbox/ drivers/firmware/samsung/ drivers/soc/samsung/ \
    drivers/thermal/samsung/ drivers/phy/samsung/ drivers/ufs/host/ \
    drivers/usb/dwc3/ drivers/mfd/ drivers/regulator/ drivers/i2c/busses/
m exynos/exynos9820-beyond2lte.dtb
echo "OK: patches applied and patched directories compiled"
