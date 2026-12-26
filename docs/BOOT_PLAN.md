# First boot plan (draft, nothing executed)

Nothing here has been tried by this project. Do not flash anything until the
"Before any flashing" list is complete.

## Goal of the first test
Kernel text on the phone screen, from a kernel running with an initramfs.
No root filesystem, no internal storage (patch 0026 keeps UFS off), one CPU
core (`maxcpus=1`).

## Boot path: direct from S-Boot (owner's decision, 2026-12-26)
No U-Boot. `scripts/build-images.sh` produces `boot.img` (header v1, our
`Image` and the test initramfs), `dtb.img` (our DTB) and `dtbo.img` (ten empty
overlays with the stock revision ranges, because the vendor overlays need the
vendor tree's labels). Odin writes them to `boot`, `dtb` and `dtbo`.
`userdata` is not written.

The test init waits 15 s and reboots into Download mode. Reaching Download
mode by itself means the kernel ran, even if the screen stays frozen: the
panel is in command mode and nothing here triggers a refresh.

Unknown until tried: whether S-Boot accepts these images and this DTB, whether
it leaves a watchdog running, whether unsigned images are accepted on this
phone, and whether the screen updates.

If the phone hangs: hold Volume Down and Power until it restarts, then enter
Download mode (Volume Up and Down while plugging the cable) and flash
`odin-restore.tar` in the AP slot.

The U-Boot route of `gangg111/S10Plus_Linux` is no longer planned.

## Before any flashing
1. Copy photos, messages and other personal data off the phone.
2. Back up `efs` (`sda3`) and keep the copy off the phone. It holds data such as
   the IMEI. Never publish it.
3. Download the stock firmware for this exact model and region (BL, AP, CP,
   CSC). The phone's boot loader is `G975FXXSGHWA3`; do not use an older boot
   loader version.
4. Check on the PC that Download mode is detected (Odin or Heimdall).
5. Check the unlock and Knox state on the Download mode screen. The kernel
   command line of the current custom kernel reports `warranty_bit=0`, which
   may be spoofed. Unlocking or flashing custom images trips Knox permanently.

Stock firmware through Download mode is the recovery route. It depends on the
boot loader itself staying intact: never flash `BL` parts from this project.

## Kernel options a test build needs
`FB_SIMPLE`, `FRAMEBUFFER_CONSOLE`, `BLK_DEV_INITRD`, `PSTORE_RAM`,
`KEYBOARD_GPIO`, `SYSCON_REBOOT_MODE`. Generic arm64 `defconfig` leaves
`FB_SIMPLE` off, so without it the screen stays blank.

## Logs
The ramoops buffer (patch 0021) sits in a region the vendor kernel also writes,
so returning to Android is likely to overwrite it. Read it from our own kernel
after a warm reset, or photograph the screen.

## Still missing
- A test on the phone.
- A shell and storage. The init only reports and reboots.
