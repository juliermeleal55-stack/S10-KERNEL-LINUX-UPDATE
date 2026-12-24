# Patch queue

Keep device-port changes as small, reviewable patches.

## Rules

- One logical change per patch.
- Include source provenance and license information.
- State the base commit to which the patch applies (see `research/SOURCES.md`).
- Explain why the patch is needed and what subsystem it changes.
- Include build/test results, or clearly state that it is untested.
- Do not add generated binaries or entire copied driver trees without checking licensing and dependencies.

Suggested naming:
`0001-arm64-dts-exynos-add-beyond2lte-board.patch`

The example name is a future placeholder, not an existing patch.

## Current series (base `bba45698ca6f`)
1. `0001` — dt-bindings: Exynos9820 pinctrl compatible.
2. `0002` — pinctrl bank data, without suspend/resume. Compile-tested only.
3. `0003` — PLL types 0817x, 0818x, 1018x.
4. `0004` — Exynos9820 clock IDs.
5. `0005` — Exynos9820 clock driver, without auto clock gating.
6. `0006` — Exynos mailbox.
7. `0007` — ACPM protocol.
8. `0008` — ACPM clocks.
9. `0009` — 9820 DVFS channel and start rates (from gangg111 patch 0110).
10. `0010` — minimal `exynos9820.dtsi`. Compiles with `dtc`; never booted.
11. `0011` — minimal beyond2lte board DTS and Makefile entry. Compiles with `dtc`; never booted.
12. `0012` — Exynos9820 UFS PHY. Compile and link tested only.

Run `scripts/check-patches.sh` on a clean tree to reproduce.
