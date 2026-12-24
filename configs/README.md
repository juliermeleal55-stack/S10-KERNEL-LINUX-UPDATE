# Kernel configuration strategy

The project will use a layered, evidence-based configuration. Do not enable every available Kconfig option: unused drivers and experimental features increase complexity, build time and potential failure surface.

## Planned layers

1. **Architecture baseline** — ARM64, required platform and generic kernel facilities.
2. **SoC layer** — Exynos 9820 drivers and dependencies verified in the selected Linux 6.1 source.
3. **Board layer** — SM-G975F / beyond2lte devices, buses, peripherals and board-specific drivers backed by source evidence.
4. **Core functionality** — storage, display, input, audio, networking, power and thermal components only as their drivers become available.
5. **Development diagnostics** — useful logging, tracing and debug options during bring-up; disabled or reduced in a later production profile where appropriate.
6. **Release profile** — only validated features and required drivers, with a documented security and performance rationale.

## Configuration sources

The eventual device configuration must be derived by comparing:
- the exact SM-G975F stock 4.14 defconfig and fragments;
- the selected Linux 6.1 tree's Kconfig symbols and dependencies;
- verified Exynos 9820 and beyond2lte device-tree sources;
- the drivers actually present or successfully ported.

An old 4.14 defconfig is a reference, not a drop-in 6.1 configuration. Kconfig symbols may have changed, moved or disappeared.

## Rules

- Do not create a speculative `beyond2lte_defconfig`.
- Do not enable a driver just because its name sounds relevant; verify hardware and dependencies.
- Prefer built-in support for essential early-boot components when the boot design requires it; use modules only when the module-loading design is known.
- Keep development and release configurations separate.
- Save the exact source revision, configuration, toolchain and build result for every tested build.
- Use `olddefconfig`/Kconfig validation only after the correct source tree and baseline config are available.

## Current status

No final defconfig or configuration fragments are approved. The kernel base and source inventory must be resolved first.
