# First boot plan (draft, nothing executed)

Nothing here has been tried by this project. Do not flash anything until the
"Before any flashing" list is complete.

## Goal of the first test
Kernel text on the phone screen, from a kernel running with an initramfs.
No root filesystem, no internal storage (patch 0026 keeps UFS off), one CPU
core (`maxcpus=1`).

## Boot path
The only route we have a reference for is the one in
`gangg111/S10Plus_Linux`: U-Boot is written to the `boot` partition with Odin,
and U-Boot loads the kernel from a filesystem. That project reports it working
on this model; we have not verified it. Its instructions put that filesystem
in `userdata`, which **erases all Android data**.

Booting our `Image` directly from Samsung's boot loader is untested and the
required boot image and DTB/DTBO layout is not established.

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
- A U-Boot build from source that we have reviewed.
- A shell in the initramfs. `initramfs/` only prints a banner; it has run under
  QEMU `virt`, not on the phone.
- A packaging script for the files U-Boot loads, and its exact load layout.
