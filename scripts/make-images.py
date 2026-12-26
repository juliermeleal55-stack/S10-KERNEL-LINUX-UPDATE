#!/usr/bin/env python3
"""Pack a test kernel the way the SM-G975F boot loader expects it.

The layout (boot image header, DT table entries, overlay revision ranges) is
read from images dumped from the owner's own phone, so no value is invented.

Usage: make-images.py --stock DIR --image Image --dtb board.dtb \
           --ramdisk initramfs.cpio.gz --dtc dtc --out DIR

DIR given to --stock holds boot.img, dtb.img and dtbo.img as read from the
phone's partitions. Outputs boot.img, dtb.img, dtbo.img, odin-test.tar and
odin-restore.tar (the dumped images, unchanged). Nothing is flashed.
"""
import argparse
import hashlib
import struct
import subprocess
import tarfile
from pathlib import Path

DT_MAGIC = 0xd7b7ab1e
NAMES = ("boot.img", "dtb.img", "dtbo.img")


def read_table(data):
    magic, _, _, esize, count, eoff, page, version = struct.unpack(">8I", data[:32])
    if magic != DT_MAGIC:
        raise SystemExit("not a DT table image")
    entries = []
    for i in range(count):
        e = struct.unpack(">8I", data[eoff + i * esize:eoff + i * esize + 32])
        entries.append((data[e[1]:e[1] + e[0]], e[2:]))
    return page, version, entries


def write_table(page, version, entries):
    offset = 32 + 32 * len(entries)
    table, blobs = b"", b""
    for blob, meta in entries:
        table += struct.pack(">8I", len(blob), offset + len(blobs), *meta)
        blobs += blob
    total = offset + len(blobs)
    head = struct.pack(">8I", DT_MAGIC, total, 32, 32, len(entries), 32, page, version)
    return head + table + blobs


def root_props(dtb):
    """Return the properties of the root node of a flattened device tree."""
    off_struct, off_strings = struct.unpack(">II", dtb[8:16])
    pos, props, depth = off_struct, {}, 0
    while True:
        token = struct.unpack(">I", dtb[pos:pos + 4])[0]
        pos += 4
        if token == 1:          # begin node
            depth += 1
            if depth > 1:
                return props
            pos = (dtb.index(b"\0", pos) + 4) & ~3
        elif token == 3:        # property
            size, name = struct.unpack(">II", dtb[pos:pos + 8])
            start = off_strings + name
            key = dtb[start:dtb.index(b"\0", start)].decode()
            props[key] = dtb[pos + 8:pos + 8 + size]
            pos = (pos + 8 + size + 3) & ~3
        elif token != 4:        # anything but nop ends the root properties
            return props


def empty_overlay(original, dtc):
    """An overlay that changes nothing but keeps the revision selectors.

    The vendor overlays refer to labels of the vendor tree and cannot be
    applied to ours.
    """
    props = root_props(original)
    strings = [s.decode() for s in props["compatible"].rstrip(b"\0").split(b"\0")]
    lines = ["/dts-v1/;", "/plugin/;", "/ {",
             "\tcompatible = %s;" % ", ".join('"%s"' % s for s in strings)]
    for key in ("dtbo-hw_rev", "dtbo-hw_rev_end"):
        if key in props:
            lines.append("\t%s = <0x%x>;" % (key, int.from_bytes(props[key], "big")))
    lines += ["\tfragment@0 {", '\t\ttarget-path = "/";',
              "\t\t__overlay__ {", "\t\t};", "\t};", "};", ""]
    return subprocess.run([dtc, "-q", "-I", "dts", "-O", "dtb"], check=True,
                          input="\n".join(lines).encode(),
                          capture_output=True).stdout


def boot_image(stock, kernel, ramdisk):
    if stock[:8] != b"ANDROID!":
        raise SystemExit("stock boot.img is not an Android boot image")
    page = struct.unpack("<I", stock[36:40])[0]
    if struct.unpack("<I", stock[40:44])[0] != 1:
        raise SystemExit("expected boot image header version 1")
    header = bytearray(stock[:page])
    struct.pack_into("<I", header, 8, len(kernel))
    struct.pack_into("<I", header, 16, len(ramdisk))
    struct.pack_into("<I", header, 24, 0)               # no second stage
    struct.pack_into("<IQ", header, 1632, 0, 0)         # no recovery DTBO
    sha = hashlib.sha1()
    for part in (kernel, ramdisk, b"", b""):
        sha.update(part)
        sha.update(struct.pack("<I", len(part)))
    header[576:608] = sha.digest().ljust(32, b"\0")

    def pad(data):
        return data + b"\0" * (-len(data) % page)

    return bytes(header) + pad(kernel) + pad(ramdisk) + b"SEANDROIDENFORCE"


def odin_tar(path, directory):
    with tarfile.open(path, "w", format=tarfile.USTAR_FORMAT) as tar:
        for name in NAMES:
            tar.add(directory / name, arcname=name)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for name in ("stock", "image", "dtb", "ramdisk", "dtc", "out"):
        ap.add_argument("--" + name, required=True)
    args = ap.parse_args()
    stock, out = Path(args.stock), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    old = {n: (stock / n).read_bytes() for n in NAMES}

    new = {"boot.img": boot_image(old["boot.img"], Path(args.image).read_bytes(),
                                  Path(args.ramdisk).read_bytes())}
    page, version, entries = read_table(old["dtb.img"])
    if len(entries) != 1:
        raise SystemExit("expected one base DTB in the stock dtb.img")
    new["dtb.img"] = write_table(page, version,
                                 [(Path(args.dtb).read_bytes(), entries[0][1])])
    page, version, entries = read_table(old["dtbo.img"])
    new["dtbo.img"] = write_table(page, version,
                                  [(empty_overlay(b, args.dtc), m) for b, m in entries])

    for name, data in new.items():
        if len(data) > len(old[name]):
            raise SystemExit("%s does not fit its partition" % name)
        (out / name).write_bytes(data)
        print(name, len(data), "of", len(old[name]), "bytes")
    odin_tar(out / "odin-test.tar", out)
    odin_tar(out / "odin-restore.tar", stock)


if __name__ == "__main__":
    main()
