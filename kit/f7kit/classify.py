"""Classifies release files by their headers, not their names.

It reads Windows PE (x64, x86, ARM64, ARM64EC, ARM64X), ELF (with the interpreter, so Android
and glibc Linux are told apart, and the load alignment, for 16 KB pages), APKs and their native
libraries, AppImages, zip and tar archives, and console images (GameCube, Wii, N64, Xbox 360 and
Switch packages). Nothing is decrypted or extracted to disk, and nothing leaves the machine.
"""

from __future__ import annotations

import io
import os
import re
import struct
import tarfile
import zipfile
from typing import Callable, Dict, Iterable, List, Optional

ReadAt = Callable[[int, int], bytes]

PE_MACHINES = {0x014C: "x86", 0x8664: "x64", 0xAA64: "arm64", 0x01C4: "armnt", 0xA641: "arm64ec", 0xA64E: "arm64x"}
ELF_MACHINES = {0x03: "x86", 0x3E: "x86_64", 0x28: "arm", 0xB7: "aarch64", 0xF3: "riscv"}
PE_SUBSYSTEMS = {1: "native", 2: "gui", 3: "console", 10: "efi"}

MAX_MEMBER_READ = 128 * 1024 * 1024  # read a whole archive member up to this size
MEMBER_HEAD = 8 * 1024 * 1024  # otherwise read this much of it
MAX_MEMBERS = 4000

CODE_EXT = (".exe", ".dll", ".so", ".appimage", ".apk", ".bin", "")


def _u16(b: bytes, o: int, be: bool = False) -> int:
    return struct.unpack_from(">H" if be else "<H", b, o)[0]


def _u32(b: bytes, o: int, be: bool = False) -> int:
    return struct.unpack_from(">I" if be else "<I", b, o)[0]


def _u64(b: bytes, o: int, be: bool = False) -> int:
    return struct.unpack_from(">Q" if be else "<Q", b, o)[0]


def _reader_for_bytes(data: bytes) -> ReadAt:
    return lambda off, n: data[off:off + n]


def _reader_for_file(fh) -> ReadAt:
    def read_at(off: int, n: int) -> bytes:
        fh.seek(off)
        return fh.read(n)
    return read_at


# ── PE ────────────────────────────────────────────────────────────────────────

def parse_pe(read_at: ReadAt) -> Optional[Dict]:
    mz = read_at(0, 64)
    if len(mz) < 64 or mz[:2] != b"MZ":
        return None
    e_lfanew = _u32(mz, 0x3C)
    nt = read_at(e_lfanew, 24)
    if len(nt) < 24 or nt[:4] != b"PE\0\0":
        return None
    machine = _u16(nt, 4)
    nsections = _u16(nt, 6)
    opt_size = _u16(nt, 20)
    characteristics = _u16(nt, 22)
    opt = read_at(e_lfanew + 24, opt_size)
    info: Dict = {
        "kind": "pe",
        "os": "windows",
        "machine": f"0x{machine:04X}",
        "arch": PE_MACHINES.get(machine, f"unknown-0x{machine:04X}"),
        "dll": bool(characteristics & 0x2000),
    }
    if len(opt) < 72:
        return info
    magic = _u16(opt, 0)
    info["pe32plus"] = magic == 0x20B
    info["subsystem"] = PE_SUBSYSTEMS.get(_u16(opt, 68), str(_u16(opt, 68)))
    dd_off = 112 if magic == 0x20B else 96
    if len(opt) < dd_off:
        return info
    num_dirs = _u32(opt, dd_off - 4)
    dirs = []
    for i in range(min(num_dirs, 16)):
        o = dd_off + 8 * i
        if o + 8 > len(opt):
            break
        dirs.append((_u32(opt, o), _u32(opt, o + 4)))
    sections = []
    sec = read_at(e_lfanew + 24 + opt_size, 40 * nsections)
    for i in range(nsections):
        s = sec[40 * i:40 * i + 40]
        if len(s) < 40:
            break
        vsize, vaddr, rawsize, rawptr = struct.unpack_from("<IIII", s, 8)
        sections.append((vaddr, max(vsize, rawsize), rawptr))

    def rva_to_off(rva: int) -> Optional[int]:
        for vaddr, size, rawptr in sections:
            if vaddr <= rva < vaddr + size:
                return rva - vaddr + rawptr
        return None

    # The load config's CHPE metadata pointer marks a hybrid image: ARM64EC code in an x64-machine
    # image, or ARM64X (ARM64 and ARM64EC in one file).
    if len(dirs) > 10 and dirs[10][0] and info["pe32plus"]:
        off = rva_to_off(dirs[10][0])
        if off is not None:
            lc = read_at(off, 264)
            if len(lc) >= 208 and _u32(lc, 0) >= 208:
                chpe = _u64(lc, 200)
                info["hybrid"] = chpe != 0
                if chpe:
                    info["arch"] = "arm64ec" if machine == 0x8664 else ("arm64x" if machine == 0xAA64 else info["arch"])
            else:
                info["hybrid"] = False
            # Volatile metadata: the compiler's list of the instructions that touch memory other threads
            # share. FEX (VolatileMetadata, on by default) keeps exact x86 memory ordering only there, so
            # an image that has it gets most of "TSO off" without the risk. The pointer is a virtual address.
            if len(lc) >= 264 and _u32(lc, 0) >= 264 and len(opt) >= 32:
                va = _u64(lc, 256)
                vm_off = rva_to_off(va - _u64(opt, 24)) if va > _u64(opt, 24) else None
                vm = read_at(vm_off, 24) if vm_off is not None else b""
                if va and len(vm) >= 24:
                    info["volatile_metadata"] = {"instructions": _u32(vm, 12) // 4, "ranges": _u32(vm, 20) // 8}
                elif va:
                    info["volatile_metadata"] = None  # outside the bytes read
                else:
                    info["volatile_metadata"] = False
        else:
            info["hybrid"] = None  # load config outside the bytes read
    return info


# ── ELF ───────────────────────────────────────────────────────────────────────

def parse_elf(read_at: ReadAt) -> Optional[Dict]:
    h = read_at(0, 64)
    if len(h) < 52 or h[:4] != b"\x7fELF":
        return None
    is64 = h[4] == 2
    be = h[5] == 2
    e_type = _u16(h, 16, be)
    machine = _u16(h, 18, be)
    info: Dict = {
        "kind": "elf",
        "arch": ELF_MACHINES.get(machine, f"unknown-0x{machine:X}"),
        "bits": 64 if is64 else 32,
        "type": {2: "executable", 3: "shared"}.get(e_type, str(e_type)),
    }
    if h[8:11] == b"AI\x02":
        info["appimage"] = True
    if is64:
        phoff, phentsize, phnum = _u64(h, 32, be), _u16(h, 54, be), _u16(h, 56, be)
    else:
        phoff, phentsize, phnum = _u32(h, 28, be), _u16(h, 42, be), _u16(h, 44, be)
    ph = read_at(phoff, phentsize * min(phnum, 64))
    load_aligns = []
    interp = None
    for i in range(min(phnum, 64)):
        e = ph[i * phentsize:(i + 1) * phentsize]
        if len(e) < (56 if is64 else 32):
            break
        p_type = _u32(e, 0, be)
        if is64:
            p_offset, p_filesz, p_align = _u64(e, 8, be), _u64(e, 32, be), _u64(e, 48, be)
        else:
            p_offset, p_filesz, p_align = _u32(e, 4, be), _u32(e, 16, be), _u32(e, 28, be)
        if p_type == 1:
            load_aligns.append(p_align)
        elif p_type == 3 and 0 < p_filesz < 256:
            interp = read_at(p_offset, p_filesz).split(b"\0")[0].decode("ascii", "replace")
    if interp:
        info["interp"] = interp
    if "linker" in (interp or "") and (interp or "").startswith("/system/"):
        info["os"] = "android"
    elif interp and ("ld-linux" in interp or interp.startswith("/lib")):
        info["os"] = "linux"
    if load_aligns:
        info["load_align"] = min(load_aligns)
        info["page_16k_ready"] = min(load_aligns) >= 0x4000
    return info


# ── console images and other magic ───────────────────────────────────────────

def _n64_normalise(head: bytes) -> Optional[bytes]:
    sig = head[:4]
    if sig == b"\x80\x37\x12\x40":
        return head
    if sig == b"\x37\x80\x40\x12":  # .v64: 16-bit byte swap
        return b"".join(head[i + 1:i + 2] + head[i:i + 1] for i in range(0, len(head) - 1, 2))
    if sig == b"\x40\x12\x37\x80":  # .n64: 32-bit little endian words
        return b"".join(head[i:i + 4][::-1] for i in range(0, len(head) - 3, 4))
    return None


def parse_console(read_at: ReadAt) -> Optional[Dict]:
    head = read_at(0, 0x440)
    if len(head) >= 0x20 and _u32(head, 0x1C, be=True) == 0xC2339F3D:
        return {
            "kind": "gc-disc",
            "platform": "gamecube",
            "game_id": head[0:6].decode("ascii", "replace"),
            "disc": head[6],
            "version": head[7],
            "title": head[0x20:0x400].split(b"\0")[0].decode("latin-1").strip(),
        }
    if len(head) >= 0x1C and _u32(head, 0x18, be=True) == 0x5D1C9EA3:
        return {"kind": "wii-disc", "platform": "wii", "game_id": head[0:6].decode("ascii", "replace"),
                "title": head[0x20:0x400].split(b"\0")[0].decode("latin-1").strip()}
    if head[:4] in (b"RVZ\x01", b"WIA\x01"):
        return {"kind": "disc-compressed", "format": head[:3].decode(), "platform": "gamecube-or-wii"}
    if head[:4] == bytes.fromhex("01C00BB1"):
        return {"kind": "disc-compressed", "format": "GCZ", "platform": "gamecube-or-wii"}
    if head[:4] == b"CISO":
        return {"kind": "disc-compressed", "format": "CISO", "platform": "gamecube-or-wii"}
    rom = _n64_normalise(head[:0x40]) if len(head) >= 0x40 else None
    if rom:
        return {"kind": "n64-rom", "platform": "n64",
                "title": rom[0x20:0x34].decode("ascii", "replace").strip(),
                "game_code": rom[0x3B:0x3F].decode("ascii", "replace")}
    if head[:4] == b"XEX2":
        return {"kind": "x360", "format": "XEX2", "platform": "xbox360"}
    for off in (0x10000, 0x2090000, 0xFDA0000):
        if read_at(off, 20) == b"MICROSOFT*XBOX*MEDIA":
            return {"kind": "x360", "format": "XISO", "platform": "xbox360"}
    if head[:4] == b"PFS0":
        return {"kind": "switch-package", "platform": "switch-family", "format": "NSP", **_pfs0_names(read_at)}
    if head[0x100:0x104] == b"HEAD":
        return {"kind": "switch-package", "platform": "switch-family", "format": "XCI"}
    if head[:4] == b"NSO0" or head[0x10:0x14] == b"NRO0":
        return {"kind": "switch-package", "platform": "switch-family", "format": "NSO/NRO"}
    return None


def _pfs0_names(read_at: ReadAt) -> Dict:
    """File names inside an NSP (a PFS0 archive). Encrypted retail NSPs hold .nca files."""
    h = read_at(0, 16)
    try:
        n, strsize = _u32(h, 4), _u32(h, 8)
        if not 0 < n < 4096:
            return {}
        strings = read_at(16 + 24 * n, strsize)
        names = [x.decode("utf-8", "replace") for x in strings.split(b"\0") if x][:n]
    except struct.error:
        return {}
    return {"entries": names[:20], "encrypted": any(x.lower().endswith((".nca", ".ncz")) for x in names)}


# ── archives and APKs ─────────────────────────────────────────────────────────

def _classify_blob(data: bytes, name: str) -> Dict:
    r = _reader_for_bytes(data)
    return parse_pe(r) or parse_elf(r) or parse_console(r) or {"kind": "unknown"}


def _apk_info(zf: zipfile.ZipFile) -> Dict:
    names = zf.namelist()
    abis = sorted({n.split("/")[1] for n in names if n.startswith("lib/") and n.count("/") >= 2})
    info: Dict = {"kind": "apk", "os": "android", "abis": abis}
    libs = [n for n in names if n.startswith("lib/arm64-v8a/") and n.endswith(".so")]
    aligned, checked = 0, 0
    for n in libs[:64]:
        with zf.open(n) as fh:
            e = parse_elf(_reader_for_bytes(fh.read(65536)))
        if e and "page_16k_ready" in e:
            checked += 1
            aligned += e["page_16k_ready"]
    if checked:
        info["libs_checked"] = checked
        info["page_16k_ready"] = aligned == checked
    info["arch"] = "arm64-v8a" if "arm64-v8a" in abis else (abis[0] if abis else "none (no native code)")
    return info


def _members_zip(zf: zipfile.ZipFile) -> Iterable:
    for zi in zf.infolist()[:MAX_MEMBERS]:
        if zi.is_dir():
            continue
        yield zi.filename, zi.file_size, (lambda zi=zi: zf.open(zi))


def _members_tar(tf: tarfile.TarFile) -> Iterable:
    for i, ti in enumerate(tf):
        if i >= MAX_MEMBERS:
            break
        if ti.isfile():
            yield ti.name, ti.size, (lambda ti=ti: tf.extractfile(ti))


def _interesting(name: str) -> bool:
    base = os.path.basename(name).lower()
    ext = os.path.splitext(base)[1]
    return ext in CODE_EXT or base.endswith((".z64", ".n64", ".v64", ".iso", ".gcm", ".xex"))


def _classify_members(members: Iterable) -> List[Dict]:
    out = []
    for name, size, opener in members:
        if not _interesting(name):
            continue
        with opener() as fh:
            data = fh.read(size if size <= MAX_MEMBER_READ else MEMBER_HEAD)
        if name.lower().endswith(".apk"):
            try:
                with zipfile.ZipFile(io.BytesIO(data)) as inner:
                    info = _apk_info(inner)
            except zipfile.BadZipFile:
                info = {"kind": "unknown"}
        else:
            info = _classify_blob(data, name)
        if info.get("kind") == "unknown":
            continue
        info.update(name=name, size=size)
        out.append(info)
    return out


def classify_path(path: str) -> Dict:
    """Classifies one file, archive or folder. Returns a dict with 'items' for containers."""
    if os.path.isdir(path):
        items = []
        for root, _dirs, files in os.walk(path):
            for f in files:
                p = os.path.join(root, f)
                if _interesting(p) or not os.path.splitext(f)[1]:
                    c = classify_path(p)
                    if c.get("kind") != "unknown":
                        c["name"] = os.path.relpath(p, path)
                        items.append(c)
        return summarise({"kind": "folder", "name": path, "items": items})
    size = os.path.getsize(path)
    lower = path.lower()
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as zf:
            names = set(zf.namelist())
            if "AndroidManifest.xml" in names and any(n.endswith(".dex") for n in names):
                info = _apk_info(zf)
            elif lower.endswith((".apks", ".xapk", ".apkm")):
                info = {"kind": "apk-bundle", "os": "android",
                        "apks": sorted(n for n in names if n.endswith(".apk"))}
            else:
                info = summarise({"kind": "archive", "format": "zip", "items": _classify_members(_members_zip(zf))})
        info.update(name=path, size=size)
        return info
    if re.search(r"\.(tar(\.(gz|xz|bz2|zst))?|tgz|txz)$", lower):
        try:
            with tarfile.open(path) as tf:
                info = summarise({"kind": "archive", "format": "tar", "items": _classify_members(_members_tar(tf))})
        except (tarfile.TarError, OSError) as e:
            info = {"kind": "archive", "format": "tar", "error": str(e), "items": []}
        info.update(name=path, size=size)
        return info
    if lower.endswith(".7z"):
        return {"kind": "archive", "format": "7z", "name": path, "size": size,
                "note": "7z is not read by the standard library: extract it and classify the folder"}
    with open(path, "rb") as fh:
        r = _reader_for_file(fh)
        info = parse_pe(r) or parse_elf(r) or parse_console(r) or {"kind": "unknown"}
    info.update(name=path, size=size)
    return info


def summarise(container: Dict) -> Dict:
    """Adds the main programs and the platforms found to an archive or folder entry."""
    items = container.get("items", [])
    mains = [i for i in items if (i.get("kind") == "pe" and not i.get("dll") and i.get("subsystem") in ("gui", "console"))
             or (i.get("kind") == "elf" and i.get("type") == "executable") or i.get("kind") in ("apk", "apk-bundle")
             or (i.get("kind") == "elf" and i.get("appimage"))]
    container["main_programs"] = [{"name": m.get("name"), "kind": m["kind"], "arch": m.get("arch"), "os": m.get("os")}
                                  for m in mains]
    container["platforms"] = sorted({f"{m.get('os') or m['kind']}/{m.get('arch')}" for m in mains})
    return container


# ── release asset names (no download) ────────────────────────────────────────

def classify_name(name: str) -> Dict:
    """Best guess from a release asset's file name, used before anything is downloaded."""
    n = name.lower()
    arch = None
    if re.search(r"(arm64|aarch64|armv8|arm64-v8a)", n):
        arch = "arm64"
    elif re.search(r"(x86[_-]?64|x64|amd64|win64)", n):
        arch = "x64"
    elif re.search(r"(\bx86\b|win32|i686|i386)", n):
        arch = "x86"
    if n.endswith((".apks", ".xapk", ".apkm")):
        return {"kind": "apk-bundle", "os": "android", "arch": arch or "unknown", "name": name}
    if n.endswith(".apk") or "android" in n:
        return {"kind": "apk" if n.endswith(".apk") else "archive", "os": "android", "arch": arch or "arm64", "name": name}
    if re.search(r"(mac|macos|osx|darwin|\.dmg$|\.pkg$)", n):
        return {"kind": "archive", "os": "macos", "arch": arch or "unknown", "name": name}
    if re.search(r"(\.appimage$|\.flatpak$|\.deb$|\.rpm$|linux|steamdeck)", n):
        return {"kind": "appimage" if n.endswith(".appimage") else "archive", "os": "linux", "arch": arch or "x64", "name": name}
    if re.search(r"(\.exe$|\.msi$|windows|(^|[^a-z])win(32|64)?([^a-z]|$))", n):
        return {"kind": "pe" if n.endswith((".exe", ".msi")) else "archive", "os": "windows", "arch": arch or "x64", "name": name}
    if re.search(r"(source|src)", n):
        return {"kind": "source", "os": None, "arch": None, "name": name}
    return {"kind": "unknown", "os": None, "arch": arch, "name": name}
