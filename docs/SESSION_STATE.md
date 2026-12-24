# Session state

## Current scope
Linux 6.1 kernel for Samsung Galaxy S10+ SM-G975F (beyond2lte), Exynos 9820, ARM64. Android userspace, One UI, ROMs and recovery remain out of scope.

## Confirmed decisions
- Base: upstream `linux-6.1.y`, pinned at `bba45698ca6f` (6.1.196).
- Newer and vendor trees are references; pins in `research/SOURCES.md`.
- No guessed DTS values or defconfig. No reliance on GitHub Actions.

## Work completed (2026-12-23, second session)
- Full repository and history audit; reference trees pinned.
- Ported Exynos9820 pin banks (patches 0001-0002); `scripts/check-patches.sh` applies them to a clean tree and compiles `drivers/pinctrl/samsung/` with W=1. checkpatch: 0 errors (run on the combined diff before splitting the binding patch).
- Trial-compiled port clock, mailbox, ACPM, PMU and TMU files on 6.1: all fail. See `docs/DRIVER_MATRIX.md`.
- No full kernel was built or linked. Nothing was run on hardware. No DTS or defconfig added.

## Later the same day
- Owner confirmed: continue on 6.1; end goal is Android (D014).
- Added patches 0003-0005 (PLL types, clock IDs, CMU driver). W=1 compile is clean; 621 clock IDs are within each CMU's limit with no duplicates.
- Open: `__init` probe with `platform_driver_register` may be unsafe on deferred probe; modpost has not been run. No clock DT binding document.

## Third pass (2026-12-23)
- Full arm64 `Image` linked with patches 0001-0005, then again with 0001-0009 and ACPM enabled (defconfig with unrelated platforms, DRM, sound, media, WLAN and Ethernet disabled). No modpost warnings.
- The `__refdata`/`__init` probe pattern in the clock driver matches `clk-exynos850.c` in 6.1; left unchanged.
- Added mailbox, ACPM protocol and ACPM clocks. The port used DVFS channel 0 and no start rate; gangg111 reports channel 1 and a zero FREQ_GET on hardware (patch 0009). The vendor DTS names channel 5, which is interrupt driven.

## Fourth pass (2026-12-23)
- Added patch 0010: minimal `exynos9820.dtsi`, extracted from the pinned U-Boot fork.
- Checked: preprocesses with `cpp` against the clock headers of patches 0004/0008; every label reference resolves.
- **Not** checked: `dtc`/`dtbs` (no `flex` in the session), bindings, hardware.
- Seen in the U-Boot fork and not yet audited: `exynos9820-beyond2lte.dts`, `-common`, `-pinctrl` and `-tmu` files.

## Current blockers
1. SoC DTSI is unvalidated and there is no board DTS, so nothing can probe on the phone yet.
2. PMU CPU hotplug hooks absent; FlexPMU/power domains have no port.
3. TMU thermal driver, PMIC and regulators not ported.
4. No DT binding documents for clocks, mailbox or ACPM.
5. Missing from the owner: board revision and stock config.

## Exact next action
On a machine with `flex`: include `exynos9820.dtsi` from a throwaway `.dts`, run `dtc` in the 6.1 tree and fix what it reports. Then audit the beyond2lte and common files of the U-Boot fork (memory, reserved memory, board revision) before writing the board DTS.
