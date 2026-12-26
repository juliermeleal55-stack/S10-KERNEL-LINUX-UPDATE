# Writes a newc (SVR4, no CRC) cpio archive. Usage: mkcpio.py <init-binary> <out.cpio>
import os, sys, struct

def entry(name, mode, data=b"", rmaj=0, rmin=0):
    nb = name.encode() + b"\0"
    hdr = "070701" + "".join("%08X" % v for v in (
        0,                 # ino
        mode,              # mode
        0, 0,              # uid, gid
        1,                 # nlink
        0,                 # mtime
        len(data),         # filesize
        0, 0,              # devmajor, devminor
        rmaj, rmin,        # rdevmajor, rdevminor
        len(nb),           # namesize
        0))                # check
    out = hdr.encode() + nb
    out += b"\0" * ((4 - len(out) % 4) % 4)
    out += data
    out += b"\0" * ((4 - len(out) % 4) % 4)
    return out

init_bin = open(sys.argv[1], "rb").read()
blob = b""
blob += entry("dev", 0o040755)
blob += entry("dev/console", 0o020600, rmaj=5, rmin=1)  # char 5:1 = /dev/console
blob += entry("dev/kmsg", 0o020600, rmaj=1, rmin=11)
blob += entry("proc", 0o040755)
blob += entry("sys", 0o040755)
blob += entry("init", 0o100755, init_bin)
blob += entry("TRAILER!!!", 0)
blob += b"\0" * ((512 - len(blob) % 512) % 512)
open(sys.argv[2], "wb").write(blob)
print("wrote", sys.argv[2], len(blob), "bytes")
