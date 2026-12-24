# Kernel development plan

## Milestone 0 — repository scaffold and scope

- [x] Create project layout and documentation.
- [x] Restrict the current phase to Linux 6.1 kernel development for SM-G975F / beyond2lte.
- [ ] Resolve upstream Linux 6.1 versus Android Common Kernel 6.1 base selection.

**Gate:** do not begin device-code porting until the base comparison is documented.

## Milestone 1 — source and baseline inventory

- [ ] Obtain the selected upstream kernel source and record its exact revision.
- [ ] Identify the exact Samsung SM-G975F stock kernel source release and license.
- [ ] Record stock kernel configuration and build metadata.
- [ ] Inventory stock device-tree sources, overlays and bindings.
- [ ] Inventory in-tree and out-of-tree drivers and module dependencies.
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
- [ ] Add the appropriate build definitions for the selected source tree.
- [ ] Establish a reproducible build environment.
- [ ] Build the generic kernel before adding device-specific changes.
- [ ] Record compiler, toolchain, configuration and exact source revision.

**Gate:** a successful build must be reproducible and its artifacts inspected before hardware testing.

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
