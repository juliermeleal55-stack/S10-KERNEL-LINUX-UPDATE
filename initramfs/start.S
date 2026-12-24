	.section .text._start, "ax"
	.global _start
_start:
	mov x29, #0
	bl init_main
1:	b 1b
