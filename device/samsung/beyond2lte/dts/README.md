# Device tree work area

No DTS/DTSI files are added yet.

Before importing or writing device-tree code, identify the exact SM-G975F board files and their provenance. Compare the stock Samsung tree with the Exynos 9820 bindings available in the selected 6.1 source.

Required inventory:
- board DTS and included DTSI files;
- panel and display-controller nodes;
- regulators and power domains;
- clocks and resets;
- pinctrl and GPIO assignments;
- interrupt routing;
- reserved memory and CMA regions;
- storage, USB, audio, camera and connectivity nodes.

Never fill unknown hardware values with guesses.
