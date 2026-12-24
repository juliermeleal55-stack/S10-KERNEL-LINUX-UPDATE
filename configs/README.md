# Kernel configuration

This directory will hold reviewed configuration fragments and, later, the final device defconfig.

Planned files (not created until verified):
- Android-required configuration fragment;
- Exynos 9820 platform fragment;
- beyond2lte board fragment;
- debug/diagnostic fragment;
- release configuration.

Do not create a speculative `beyond2lte_defconfig`. First inspect the ACK tree, the stock SM-G975F config and the Kconfig symbols for drivers that are actually available.
