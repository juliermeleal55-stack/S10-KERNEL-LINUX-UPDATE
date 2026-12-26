/*
 * Minimal PID 1 for the beyond2lte first-boot test initramfs.
 * Freestanding: no libc, raw aarch64 syscalls only.
 * It writes to /dev/console and to the kernel log (so that ramoops keeps
 * it), waits 15 seconds and reboots into Samsung's Download mode. The reboot
 * shows that the kernel ran even if the screen never updates, and leaves the
 * phone ready to be restored with Odin.
 */

#define SYS_openat     56
#define SYS_write      64
#define SYS_nanosleep 101
#define SYS_reboot    142

#define AT_FDCWD              (-100)
#define REBOOT_MAGIC1         0xfee1deadL
#define REBOOT_MAGIC2         672274793L
#define REBOOT_CMD_RESTART2   0xa1b2c3d4L
#define BOOT_WAIT_SECONDS     15

static long sys4(long nr, long a, long b, long c, long d)
{
	register long x8 __asm__("x8") = nr;
	register long x0 __asm__("x0") = a;
	register long x1 __asm__("x1") = b;
	register long x2 __asm__("x2") = c;
	register long x3 __asm__("x3") = d;
	__asm__ volatile("svc #0"
			 : "+r"(x0)
			 : "r"(x1), "r"(x2), "r"(x3), "r"(x8)
			 : "memory", "cc");
	return x0;
}

static unsigned long str_len(const char *s)
{
	unsigned long n = 0;

	while (s[n])
		n++;
	return n;
}

static long kmsg = -1;

static void out(const char *s)
{
	sys4(SYS_write, 1, (long)s, (long)str_len(s), 0);
	if (kmsg >= 0)
		sys4(SYS_write, kmsg, (long)s, (long)str_len(s), 0);
}

void init_main(void);

void init_main(void)
{
	static const char banner[] =
		"S10-KERNEL-LINUX-UPDATE: first-boot test init is running\n";
	/* struct timespec { tv_sec = 1, tv_nsec = 0 } */
	static const long ts[2] = { 1, 0 };
	int i;

	kmsg = sys4(SYS_openat, AT_FDCWD, (long)"/dev/kmsg", 1 /* O_WRONLY */, 0);

	out(banner);
	for (i = 0; i < BOOT_WAIT_SECONDS; i++) {
		out("init: alive\n");
		sys4(SYS_nanosleep, (long)ts, 0, 0, 0);
	}

	out("init: rebooting to Download mode\n");
	sys4(SYS_reboot, REBOOT_MAGIC1, REBOOT_MAGIC2, REBOOT_CMD_RESTART2,
	     (long)"download");

	/* PID 1 must not exit */
	for (;;)
		sys4(SYS_nanosleep, (long)ts, 0, 0, 0);
}
