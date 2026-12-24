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

## Current blockers
1. No full kernel link yet, so the clock driver is unchecked by modpost.
2. Mailbox/ACPM need a consistent backport (DVFS and TMU depend on it).
3. PMU hotplug hooks absent; FlexPMU/power domains have no port.
4. No SoC or board DTS.
5. Missing from the owner: board revision, stock kernel release and stock config.

## Exact next action
Build and link a full arm64 `Image` with patches 0001-0005 to run modpost, fix any section mismatch, then start the mailbox/ACPM backport.
