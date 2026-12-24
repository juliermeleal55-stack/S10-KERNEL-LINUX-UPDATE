# Kernel modules

Track module requirements here before attempting to reuse or rebuild them.

For each module, record:
- module name and subsystem;
- source repository and exact commit;
- license;
- required symbols and dependencies;
- expected kernel/KMI;
- whether source is available;
- build result and device test.

Do not assume modules from the Samsung 4.14 kernel can load into Linux 6.1. Do not commit proprietary module binaries or firmware without permission and a clear redistribution basis.
