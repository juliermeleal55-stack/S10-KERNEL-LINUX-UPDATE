#!/bin/sh
# Builds the first-boot test initramfs (untested on hardware).
# Needs clang and ld.lld. No busybox, no libc, no network.
# Output goes to initramfs/out/ (not committed).
set -e
D=$(cd "$(dirname "$0")" && pwd)
O="$D/out"
mkdir -p "$O"
clang --target=aarch64-linux-gnu -O2 -ffreestanding -fno-stack-protector -fno-pic \
      -mgeneral-regs-only -c "$D/init.c" -o "$O/init.o"
clang --target=aarch64-linux-gnu -c "$D/start.S" -o "$O/start.o"
ld.lld -static -e _start -o "$O/init" "$O/start.o" "$O/init.o"
python3 -I "$D/mkcpio.py" "$O/init" "$O/initramfs.cpio"
gzip -9 -f -k "$O/initramfs.cpio"
