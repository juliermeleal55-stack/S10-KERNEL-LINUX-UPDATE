# Porting plan

## Milestone 0 — repository scaffold

- [x] Create project layout and documentation.
- [ ] Record the exact upstream ACK manifest revision.
- [ ] Record the exact common kernel commit.

## Milestone 1 — source and baseline inventory

- [ ] Obtain the official `common-android14-6.1` manifest checkout.
- [ ] Identify the exact Samsung SM-G975F stock kernel source release.
- [ ] Save the stock kernel configuration and build metadata.
- [ ] Inventory the stock device tree, overlays and boot image format.
- [ ] Record loaded kernel modules and their dependencies.
- [ ] Record Android version, vendor interface and module ABI expectations.

**Gate:** no device code is written until the stock baseline and source provenance are documented.

## Milestone 2 — device description

- [ ] Identify the correct Exynos 9820 DTS/DTSI files and bindings.
- [ ] Map the S10+ board-specific nodes against verified stock sources.
- [ ] Identify regulators, clocks, pinctrl, interrupt and reserved-memory dependencies.
- [ ] Create a minimal device configuration only after the inventory is complete.

**Gate:** DTS must pass the kernel's device-tree validation and contain no guessed hardware values.

## Milestone 3 — Android and vendor compatibility

- [ ] Identify required Android kernel interfaces (Binder, namespaces, security and other enabled features).
- [ ] Compare the target Android release requirements with the selected ACK branch.
- [ ] Inventory Samsung vendor modules and exported symbol dependencies.
- [ ] Decide which modules can be rebuilt, replaced or cannot be carried forward.
- [ ] Check KMI/ABI compatibility; do not assume 4.14 vendor modules can load on 6.1.

**Gate:** module compatibility is demonstrated, not inferred from matching filenames.

## Milestone 4 — subsystem bring-up

Bring up and test one subsystem at a time, starting with boot-critical items:
1. boot and early console;
2. storage and filesystems;
3. interrupts, clocks and regulators;
4. display;
5. power and thermal;
6. USB and connectivity;
7. audio, sensors and camera.

Keep a test log for each change and revert isolated regressions.

## Milestone 5 — build and packaging

- [ ] Add device-specific Kleaf definitions only after the ACK checkout is inspected.
- [ ] Produce a reproducible ARM64 build.
- [ ] Inspect kernel image, DTB/DTBO and module outputs.
- [ ] Determine the exact Samsung boot/recovery packaging requirements.
- [ ] Keep a known-good recovery path and verify image/partition compatibility before any device test.

## Milestone 6 — device validation

- [ ] First boot test with a reversible test method, if the device boot chain supports it.
- [ ] Capture early boot logs and kernel panic information.
- [ ] Validate each subsystem.
- [ ] Test reboot, charging, idle, suspend/resume and thermal behavior.
- [ ] Only mark a build as usable after repeatable tests.

## Working rule

A build failure is diagnostic information. Record the first meaningful error, the changed files and the exact source revision before changing multiple subsystems.
