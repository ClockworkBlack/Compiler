"""The day-one ladder: picks how a release runs on the phone, best path first.

Order (report 05, section 1; corrected by reports 06-11):
  1 native Android APK
  2 Windows ARM64 build in GameNative (Proton 11 ARM64, no FEX) - experimental
  3 Windows x64 build in GameNative (Proton 11 ARM64EC + FEX) - the guaranteed day-one path
  4 Linux ARM64 build (Termux:X11 + Turnip today) - experimental
  5 streaming from a PC
Console images go to the matching runner or emulator instead. Switch 2 recompiles are not run
under FEX: the original game goes to a native ARM64 runner.
"""

from __future__ import annotations

from typing import Dict, List, Optional

RUNGS: Dict[str, Dict] = {
    "native-apk": {"rank": 1, "title": "Native Android APK", "backend": "android", "template": "native-apk"},
    "gamenative-arm64": {"rank": 2, "title": "Windows ARM64 build in GameNative (Proton 11 ARM64, no FEX)",
                         "backend": "gamenative", "template": "gamenative-arm64"},
    "gamenative-x64": {"rank": 3, "title": "Windows x64 build in GameNative (Proton 11 ARM64EC + FEX)",
                       "backend": "gamenative", "template": "gamenative-x64"},
    "linux-arm64": {"rank": 4, "title": "Linux ARM64 build (Termux:X11 + Turnip)", "backend": "termux-x11",
                    "template": "linux-arm64"},
    "stream": {"rank": 5, "title": "Stream from a PC (Moonlight + Sunshine)", "backend": "moonlight", "template": "stream"},
    "switch2-runner": {"rank": 1, "title": "Original game in a native ARM64 Switch 2 runner (Banana Native first)",
                       "backend": "banana-native", "template": "switch2-runner"},
    "dolphin": {"rank": 1, "title": "Disc image in Dolphin for Android", "backend": "dolphin", "template": "gamecube-dolphin"},
    "n64-port": {"rank": 1, "title": "Your own N64 ROM in a native port", "backend": "android", "template": "native-apk"},
    "x360-port": {"rank": 1, "title": "Xbox 360 game through a recompiled port", "backend": "android", "template": "native-apk"},
}

# N64 game codes (the two letters in the ROM header) with a known native Android port.
N64_PORTS = {
    "ZL": "The Legend of Zelda: Ocarina of Time -> Ship of Harkinian for Android (linkzenic/Shipwright-Ports)",
    "ZS": "The Legend of Zelda: Majora's Mask -> Zelda64Recomp-Android (linkzenic/Zelda64Recomp-Android)",
}

# The 8 Elite's Oryon cores have no 32-bit (AArch32) mode, so 32-bit-only apps cannot run.
NO_AARCH32 = True


def add_android_port(paths: List[Dict], repo: str) -> List[Dict]:
    """Marks the native-APK rung ready when a tracked community Android build exists."""
    note = f"community Android build: {repo} (check that its version matches this release)"
    for p in paths:
        if p["kind"] == "native-apk":
            p["status"] = "ready"
            p["notes"] = [note] + [n for n in p["notes"] if not n.startswith("no APK yet")]
            break
    else:
        paths.append(_path("native-apk", "ready", [], [note]))
    bucket = {"ready": 0.0, "experimental": 1.0, "manual": 2.0, "not-recommended": 3.0, "unavailable": 4.0}
    paths.sort(key=lambda p: (1.5 if p["kind"] == "stream" else bucket[p["status"]], p["rank"]))
    return paths


def _path(kind: str, status: str, assets: List[str], notes: List[str]) -> Dict:
    r = dict(RUNGS[kind])
    r.update(kind=kind, status=status, assets=sorted(set(assets)), notes=notes)
    return r


def _flatten(items: List[Dict]) -> List[Dict]:
    out = []
    for it in items:
        if it.get("kind") in ("archive", "folder"):
            for m in it.get("items", []):
                m = dict(m)
                m["container"] = it.get("name")
                out.append(m)
            if not it.get("items"):
                out.append(it)
        else:
            out.append(it)
    return out


def select(items: List[Dict], family: Optional[str] = None, has_source: bool = False) -> List[Dict]:
    """Returns candidate paths, best first. items come from classify_path() or classify_name()."""
    found: Dict[str, Dict] = {}

    def add(kind: str, status: str, asset: Optional[str], note: Optional[str] = None):
        p = found.setdefault(kind, {"status": status, "assets": [], "notes": []})
        order = ["ready", "experimental", "manual", "not-recommended", "unavailable"]
        if order.index(status) < order.index(p["status"]):
            p["status"] = status
        if asset:
            p["assets"].append(asset)
        if note and note not in p["notes"]:
            p["notes"].append(note)

    for it in _flatten(items):
        name = it.get("name") or it.get("container") or "?"
        kind, os_, arch = it.get("kind"), it.get("os"), (it.get("arch") or "")
        if kind == "apk":
            abis = it.get("abis")
            if abis is not None and "arm64-v8a" not in abis:
                add("native-apk", "unavailable", name,
                    "no arm64-v8a code: the 8 Elite cannot run 32-bit apps" if abis else "APK has no native code listed")
            else:
                note = None
                if it.get("page_16k_ready") is False:
                    note = "native libraries are not 16 KB aligned: fine on today's 4 KB pages, will not load on a 16 KB-page system"
                add("native-apk", "ready", name, note)
        elif kind == "apk-bundle":
            add("native-apk", "ready", name, "split APK bundle: install with an installer that handles bundles")
        elif kind == "pe" and not it.get("dll", False):
            if arch in ("arm64", "arm64x"):
                add("gamenative-arm64", "experimental", name,
                    "needs ARM64 (or ARM64X) DXVK/VKD3D-Proton in the container; a Vulkan renderer avoids them")
                if arch == "arm64x":
                    add("gamenative-x64", "ready", name, "ARM64X image: also runs as x64-compatible ARM64EC")
            elif arch in ("x64", "arm64ec"):
                add("gamenative-x64", "ready", name,
                    "ARM64EC code inside: those parts run natively" if arch == "arm64ec" else None)
            elif arch == "x86":
                add("gamenative-x64", "ready", name, "32-bit Windows program: runs through WoW64")
        elif kind in ("elf", "appimage"):
            if arch in ("aarch64", "arm64"):
                if os_ == "android":
                    add("linux-arm64", "experimental", name, "bare Android program, not an app: run it in Termux")
                else:
                    add("linux-arm64", "experimental", name, "glibc Linux build: needs Termux:X11 or a glibc runner")
            else:
                add("stream", "ready", name, f"{arch or 'non-ARM'} Linux build: no on-device path; stream it")
        elif kind in ("gc-disc", "wii-disc", "disc-compressed"):
            add("dolphin", "ready", name, f"game ID {it['game_id']}" if it.get("game_id") else None)
        elif kind == "n64-rom":
            code = (it.get("game_code") or "")[1:3]
            add("n64-port", "ready" if code in N64_PORTS else "manual", name,
                N64_PORTS.get(code, "check the port catalogue for a native port of this game"))
        elif kind == "x360":
            add("x360-port", "manual", name, "Xbox 360 games run here only through a recompiled port (for example an Android fork)")
        elif kind == "switch-package":
            add("switch2-runner", "ready", name, "the runner uses your own dump; see the switch2-runner template")
        elif kind == "pe" and it.get("dll"):
            continue
        elif kind == "archive" and os_ in ("windows", "linux", "android", "macos"):
            # From names only: map to the matching rung, marked for a header check after download.
            note = "guessed from the file name; run 'f7 classify' on the download to confirm"
            if os_ == "android":
                add("native-apk", "ready", name, note)
            elif os_ == "windows":
                add("gamenative-arm64" if arch == "arm64" else "gamenative-x64",
                    "experimental" if arch == "arm64" else "ready", name, note)
            elif os_ == "linux":
                add("linux-arm64" if arch == "arm64" else "stream", "experimental" if arch == "arm64" else "ready", name, note)

    if family == "switch2-recomp":
        for k in ("gamenative-x64", "gamenative-arm64", "linux-arm64"):
            if k in found:
                found[k]["status"] = "not-recommended"
                found[k]["notes"].append(
                    "Switch 2 PC recompiles need Vulkan 1.3 mesh shaders, AVX2 (Linux build), 16 GB of RAM and about "
                    "60 GB to build (report 05); run the original game in a native runner instead")
        add("switch2-runner", "ready", None, "Banana Native on the system driver first; Anka Native as the fallback (reports 06-07)")

    if has_source and "native-apk" not in found:
        add("native-apk", "manual", None, "no APK yet: an Android build from source is possible for N64Recomp/RT64, "
            "libultraship and ReXGlue projects (report 05, lane P2)")
    if has_source and "gamenative-arm64" not in found:
        add("gamenative-arm64", "manual", None, "no Windows ARM64 build: one can be cross-compiled with llvm-mingw "
            "(report 05, lane P3), built locally against your own game data")
    add("stream", "ready", None, "always available with a PC")

    # Ready on-device paths first, then experimental ones, then streaming (it needs a PC running),
    # then paths that need a build, then the ones that should not be used. Rank breaks ties.
    bucket = {"ready": 0.0, "experimental": 1.0, "manual": 2.0, "not-recommended": 3.0, "unavailable": 4.0}
    paths = [_path(k, v["status"], v["assets"], v["notes"]) for k, v in found.items()]
    paths.sort(key=lambda p: (1.5 if p["kind"] == "stream" else bucket[p["status"]], p["rank"]))
    return paths
