# Kernel development plan

## Milestone 0 — repository scaffold and source selection
- [x] Create project layout and documentation.
- [x] Restrict the current phase to Linux 6.1 kernel development for SM-G975F / beyond2lte.
- [x] Select upstream Linux stable `linux-6.1.y` as the clean source base.
- [x] Compare the initial Exynos 9820 platform-file inventory in upstream 6.1 and ACK 6.1.

**Finding:** neither checked tree contains the Exynos 9820 SoC DTSI, beyond2lte board DTS, Exynos 9820 DTB entry, or 9820-specific entries in the inspected Samsung clock/SoC Makefiles.

## Milestone 1 — source and baseline inventory
- [x] Obtain the selected upstream kernel source and record exact commit SHA.
- [ ] Identify the exact Samsung SM-G975F stock kernel source release and license.
- [ ] Record stock kernel configuration and build metadata.
- [ ] Inventory stock device-tree sources, overlays and bindings.
- [ ] Inventory in-tree and out-of-tree drivers and module dependencies.
- [ ] Audit the S10Plus_Linux mainline port by subsystem; identify changes that can be safely backported from its newer base.
- [ ] Identify required firmware and external source dependencies without copying unlicensed binaries.

**Gate:** no device code is written until source provenance and the stock baseline are documented.

## Milestone 2 — Exynos 9820 device description
- [ ] Identify correct Exynos 9820 and S10+ DTS/DTSI files and bindings.
- [ ] Map board-specific nodes from verified stock sources.
- [ ] Identify regulators, clocks, resets, pinctrl, interrupts and reserved-memory dependencies.
- [ ] Prepare a minimal device configuration only after the inventory is complete.

**Gate:** device-tree data must be evidence-based and pass the selected kernel's validation.

## Milestone 3 — driver porting assessment
- [ ] Inventory each required Samsung 4.14 driver.
- [ ] Compare its APIs and dependencies with the selected Linux 6.1 base.
- [ ] Classify each driver: reusable, needs porting, replaceable, unavailable or not yet assessed.
- [ ] Record licensing and source provenance.
- [ ] Port in isolated, reviewable changes, one subsystem at a time.

**Gate:** do not assume old modules can be loaded unchanged on Linux 6.1.

## Milestone 4 — kernel configuration and build
- [ ] Derive a real ARM64 configuration from verified device sources.
- [ ] Add the appropriate build definitions for the selected upstream tree.
- [ ] Establish a reproducible build environment.
- [ ] Build the generic kernel before adding device-specific changes.
- [ ] Record compiler, toolchain, configuration and exact source revision.

**Gate:** a successful build must be reproducible and artifacts inspected before hardware testing.

## Milestone 5 — kernel-level validation
- [ ] Validate image and device-tree artifacts.
- [ ] Run static checks and relevant kernel tests.
- [ ] Record warnings, unresolved symbols and configuration gaps.
- [ ] Validate individual drivers where test hardware or suitable test methods exist.

**Gate:** no claim of device functionality without repeatable evidence.

## Later phases — explicitly deferred
Android userspace/ROM integration, One UI, TWRP/recovery packaging, device boot debugging and userspace bug fixing are deferred until after the kernel-development phase.

## Working rule
A build failure is diagnostic information. Record the first meaningful error, changed files, toolchain and exact source revision before changing multiple subsystems.

## Current order of work (2026-12-23)
1. Pinctrl bank data — done, compile-tested (patches 0001-0002).
2. Clock PLL types and CMU driver — done, compile-tested (patches 0003-0005).
3. Mailbox, ACPM IPC and ACPM clocks — done, compile and link tested (patches 0006-0009). TMU thermal driver pending.
4. PMU CPU hotplug hooks; FlexPMU/power domains design.
5. SoC DTSI, then beyond2lte DTS (needs board revision and stock data).
6. Device configuration (needs the stock config).

**Open decision for the owner:** D002 fixes 6.1. The known 9820 work is on 7.2/7.4, so 6.1 means backporting. Moving the base would reduce that work but is not decided.
