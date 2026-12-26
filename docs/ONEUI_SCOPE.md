# Scope for a OneUI target (draft, nothing built or tested)

Status key: **have** = a patch in this repo that compiles; **partial** =
some of it exists; **missing** = not started; **unknown** = not checked.

This project is a mainline 6.1 kernel with Samsung-specific bring-up. Running
stock One UI on it needs much more than the kernel. The stock phone runs a
vendor 4.14 kernel with a vendor partition, Samsung HALs and TrustZone services.

## Kernel base
- Mainline 6.1 (this repo) vs vendor 4.14 (stock, and the custom kernel the owner
  is running). Userspace and vendor blobs assume the vendor kernel's ABI and
  drivers. **Unknown:** how much of One UI's userspace works on mainline 6.1.

## Boot and partitions
- **partial:** kernel boots only if the stock boot loader accepts our image
  layout. Reference route uses U-Boot and erases `userdata`. See `BOOT_PLAN.md`.
- **missing:** Android boot image format (`boot` + `dtbo`) for our kernel.
- **missing:** `vendor` and `system` partitions from stock firmware, and the
  matching init, SELinux policy and dm-verity/AVB handling.

## Storage
- **partial:** UFS PHY (0012), UFS host (0013). UFS is disabled in the DT (0026).
- **missing:** verified UFS boot path; LUN layout; `efs` protection.

## Display and GPU
- **missing:** Samsung display path (panel driver, DPU/decon). Only a simple
  framebuffer is planned.
- **partial:** Mali-G76 node (0020, disabled). Panfrost exists upstream; the
  G3D power sequence is not ported.

## Power and CPU
- **partial:** clocks (0004-0005), ACPM (0006-0009), power domains (0017),
  TMU (0018), OPPs (0019), CPU hotplug hooks (0022-0023).
- **partial:** PMIC S2MPS19 MFD and regulators (0027-0033, disabled in the DT;
  no IRQ or RTC).
- **missing:** suspend/resume (not supported; keep off).

## Connectivity and peripherals
- **missing:** Wi-Fi, Bluetooth, modem (CP/RIL), GPS, audio codec, USB SuperSpeed
  and Type-C. USB 2.0 HS is partial (0015-0016).
- **missing:** sensors, fingerprint, camera, touch, charging/fuel gauge.

## Security
- **missing:** TrustZone/TEE and Samsung security services that stock One UI uses
  (Knox, keystore, Secure Folder, biometric unlock).
- **Knox:** unlocking the bootloader or flashing a custom image trips Knox
  permanently. Several One UI features and bank apps stop working after that.

## Stages (each needs the previous one)
1. Text on the screen from our kernel with an initramfs (`BOOT_PLAN.md`).
2. Storage read and write from our kernel.
3. Boot a userspace (any, not One UI) with input and network.
4. Import stock vendor partition and check which HALs load on 6.1.
5. Try One UI boot with the stock `system` image.

Stages 1-3 are the realistic target for the near future. Stage 5 is not
planned yet and may need a different kernel base.

## Needs from the owner
- Confirmation that a Knox-tripped phone is acceptable.
- Stock firmware files for this exact model and region (not in the repo).
- Logs from each test stage. Nothing above is validated on hardware.
