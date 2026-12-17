"""Builders for synthetic binaries and a fake adb, so the tests need no phone and no game files."""

from __future__ import annotations

import io
import os
import struct
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

FIXTURES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures")


def pe(machine: int, dll: bool = False, subsystem: int = 2, chpe: int = 0, volatile=None) -> bytes:
    """A minimal PE32+ image with one section holding a load config directory. volatile is None for no
    volatile metadata, or (instructions, ranges) for a table of that size."""
    e_lfanew = 0x80
    opt_size = 240  # PE32+ optional header with 16 data directories
    sect_off = e_lfanew + 24 + opt_size
    raw_ptr = 0x400
    lc_rva = 0x1000
    out = bytearray(0x600)
    out[0:2] = b"MZ"
    struct.pack_into("<I", out, 0x3C, e_lfanew)
    out[e_lfanew:e_lfanew + 4] = b"PE\0\0"
    struct.pack_into("<HHIIIHH", out, e_lfanew + 4, machine, 1, 0, 0, 0, opt_size, 0x2022 if dll else 0x0022)
    o = e_lfanew + 24
    struct.pack_into("<H", out, o, 0x20B)
    struct.pack_into("<H", out, o + 68, subsystem)
    struct.pack_into("<I", out, o + 108, 16)  # NumberOfRvaAndSizes
    struct.pack_into("<II", out, o + 112 + 8 * 10, lc_rva, 0x140)  # load config directory
    struct.pack_into("<8sIIIIIIHHI", out, sect_off, b".rdata\0\0", 0x200, lc_rva, 0x200, raw_ptr, 0, 0, 0, 0, 0x40000040)
    struct.pack_into("<I", out, raw_ptr, 0x140)  # load config Size
    struct.pack_into("<Q", out, raw_ptr + 200, chpe)
    if volatile is not None:
        image_base = 0x140000000
        struct.pack_into("<Q", out, o + 24, image_base)
        struct.pack_into("<Q", out, raw_ptr + 256, image_base + lc_rva + 0x150)  # a virtual address
        struct.pack_into("<IIIIII", out, raw_ptr + 0x150, 24, 1, 0x1180, volatile[0] * 4, 0x11C0, volatile[1] * 8)
    return bytes(out)


def elf(machine: int = 0xB7, interp: str = "", etype: int = 2, align: int = 0x4000, appimage: bool = False) -> bytes:
    phnum = 2 if interp else 1
    out = bytearray(0x400)
    out[0:4] = b"\x7fELF"
    out[4], out[5], out[6] = 2, 1, 1
    if appimage:
        out[8:11] = b"AI\x02"
    struct.pack_into("<HHI", out, 16, etype, machine, 1)
    struct.pack_into("<Q", out, 32, 64)  # phoff
    struct.pack_into("<HH", out, 54, 56, phnum)
    struct.pack_into("<IIQQQQQQ", out, 64, 1, 5, 0, 0, 0, 0x1000, 0x1000, align)
    if interp:
        s = interp.encode() + b"\0"
        struct.pack_into("<IIQQQQQQ", out, 64 + 56, 3, 4, 0x200, 0x200, 0x200, len(s), len(s), 1)
        out[0x200:0x200 + len(s)] = s
    return bytes(out)


def gamecube(game_id: str = "GN7E69", title: str = "NFL STREET 2") -> bytes:
    out = bytearray(0x800)
    out[0:6] = game_id.encode()
    struct.pack_into(">I", out, 0x1C, 0xC2339F3D)
    out[0x20:0x20 + len(title)] = title.encode()
    return bytes(out)


def n64(code: str = "NZLE", title: str = "THE LEGEND OF ZELDA", order: str = "z64") -> bytes:
    rom = bytearray(0x1000)
    rom[0:4] = b"\x80\x37\x12\x40"
    rom[0x20:0x20 + len(title)] = title.encode().ljust(20)[:20]
    rom[0x3B:0x3F] = code.encode()
    if order == "v64":
        return b"".join(bytes(rom[i + 1:i + 2] + rom[i:i + 1]) for i in range(0, len(rom), 2))
    return bytes(rom)


def apk(libs=(("arm64-v8a", 0x4000),)) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        zf.writestr("AndroidManifest.xml", b"\x03\x00\x08\x00")
        zf.writestr("classes.dex", b"dex\n035\0")
        for abi, align in libs:
            zf.writestr(f"lib/{abi}/libmain.so", elf(etype=3, align=align))
    return buf.getvalue()


class FakeAdb:
    """Answers adb shell commands from a table of (substring, output)."""

    def __init__(self, table, serial="R5CXTEST1234"):
        self.table = table
        self.serial = serial
        self.calls = []

    def ensure_device(self):
        return self.serial

    def version(self):
        return "Android Debug Bridge version 1.0.41"

    def shell(self, cmd, timeout=None, check=False, label="adb.shell"):
        self.calls.append(cmd)
        for key, out in self.table:
            if key in cmd:
                return out
        return ""
