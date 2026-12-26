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
13. `0013` — Exynos9820 UFS host (no inline encryption).
14. `0014` — DTS: UFS.
15. `0015` — high-speed USB (PHY and DWC3 glue).
16. `0016` — DTS: USB.
17. `0017` — Exynos9820 power domains.
18. `0018` — ACPM TMU thermal driver.
19. `0019` — DTS: OPPs, thermal zones, power domains.
20. `0020` — DTS: Mali-G76 node, disabled.
21. `0021` — beyond2lte memory map from an 8 GB unit, plus ramoops. Compile-tested only.
22. `0022` — core power hotplug hooks (reimplemented from the vendor sequences).
23. `0023` — DTS: CPU interrupt generator, `maxcpus=1`.
24. `0024` — DTS: PMU software reset and Samsung reboot modes.
25. `0025` — DTS: alive pin banks, volume and power keys.
26. `0026` — DTS: UFS disabled for first boot tests.
27. `0027` — partial S2MPS19 PMIC core over ACPM (PMICID read only). Compile-tested (W=1); not run on hardware.
28. `0028` — partial S2MPS19 voltage regulators (LDO, BUCK, BUCK-BOOST) and PMIC block regmap. Compile-tested (W=1); not run on hardware.
29. `0029` — beyond2lte: S2MPS19 PMIC node and its 34 regulator nodes, values from the vendor DTS. DTB compiles (manual dtc); not booted.
30. `0030` — dt-bindings: `mfd/samsung,s2mps19.yaml`. Schema checked by hand (YAML parse, DTB properties and regulator names); `dt_binding_check` not run (dtschema not installed). Maintainers left empty on purpose.
31. `0031` — i2c: exynos5 HSI2C clears the USI reset for USI v2 controllers (DT `samsung,usi-i2c-v2`). Compile-tested (W=1); not run on hardware.
32. `0032` — S2MPS19: update bits through the ACPM firmware; skip disabled regulator nodes.
33. `0033` — beyond2lte: disable the PMIC and the 11 rails without `regulator-always-on`.

None of 0013-0033 has been tested on hardware. No patch carries a `Signed-off-by`; a person must add it before any upstream submission.

Run `scripts/check-patches.sh` on a clean tree to reproduce.
