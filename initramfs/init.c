/*
 * Minimal PID 1 for the beyond2lte first-boot test initramfs.
 * Freestanding: no libc, raw aarch64 syscalls only.
 * It prints a banner to /dev/console (the framebuffer console when
 * FRAMEBUFFER_CONSOLE is enabled) and then never exits, because the
 * kernel panics if PID 1 exits.
 */

#define SYS_write      64
#define SYS_nanosleep 101

static long sys3(long nr, long a, long b, long c)
{
	register long x8 __asm__("x8") = nr;
	register long x0 __asm__("x0") = a;
	register long x1 __asm__("x1") = b;
	register long x2 __asm__("x2") = c;
	__asm__ volatile("svc #0"
			 : "+r"(x0)
			 : "r"(x1), "r"(x2), "r"(x8)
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

static void out(const char *s)
{
	sys3(SYS_write, 1, (long)s, (long)str_len(s));
}

void init_main(void);

void init_main(void)
{
	static const char banner[] =
		"\n"
		"==============================================\n"
		" S10-KERNEL-LINUX-UPDATE: first-boot test init\n"
		" Kernel text on screen. Nothing is mounted.\n"
		" Nothing here is validated on SM-G975F yet.\n"
		"==============================================\n";
	/* struct timespec { tv_sec = 1, tv_nsec = 0 } */
	static const long ts[2] = { 1, 0 };

	out(banner);
	for (;;) {
		out("init: alive\n");
		sys3(SYS_nanosleep, (long)ts, 0, 0);
	}
}
