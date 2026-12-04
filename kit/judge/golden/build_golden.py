"""Builds golden.json: the judge's golden set, from the repository's own files.

    python3 kit/judge/golden/build_golden.py            # write golden.json
    python3 kit/judge/golden/build_golden.py --check    # exit 1 if golden.json is not what this script writes

Every item is a staged line, the text of the source section the judge is given, the candidate chain lines and the
four expected verdicts. The source texts are cut from the files named in each item (file and lines, or the words a
line starts with), so the excerpt can be read again at its place. The chain lines are read from chain/ as they
stand. golden.json is the frozen copy the judge grades against; this script is how it was made and how to check it.

75 items: 24 good lines (from chain data lines the 3 Dec audit marked "Match"), 36 bad lines (one deliberate fault
each, 9 per verdict) and 15 whose right answer is "cannot tell" on one verdict (5 each for label, faithful and
against the chain). 15 are held back as the test split: 5 good, 7 bad, 3 "cannot tell".
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "kit"))
from f7kit.chain import Chain  # noqa: E402

OUT = Path(__file__).with_name("golden.json")
CHAIN = Chain()
P, F, U = "pass", "fail", "cannot tell"
VERDICTS = ("label", "one_fact", "faithful", "chain")


def lines(path: str, a: int, b: int) -> str:
    return "\n".join((ROOT / path).read_text(encoding="utf-8").splitlines()[a - 1:b]).strip()


def find(path: str, start: str) -> int:
    for n, l in enumerate((ROOT / path).read_text(encoding="utf-8").splitlines(), 1):
        if l.lstrip().startswith(start):
            return n
    raise SystemExit(f"{path}: no line starts with {start!r}")


def before_note(path: str, start: str, context: int = 0, marker: str = "*Corrected") -> str:
    """The line that starts with `start`, cut before its correction note, after `context` lines above it: the
    stale statement as a report read before 3 Dec."""
    n = find(path, start)
    text = (ROOT / path).read_text(encoding="utf-8").splitlines()
    line = text[n - 1]
    cut = line[:line.index(marker)].rstrip() if marker in line else line
    return "\n".join(text[n - 1 - context:n - 1] + [cut]).strip()


def cand(*ids: str) -> list:
    out = []
    for i in ids:
        r = CHAIN.rows[i]
        label = r.label or ""
        out.append({"id": i, "text": f"{label} {r.text}".strip()[:600]})
    return out


def v(label=(P, ""), one_fact=(P, ""), faithful=(P, ""), chain=(P, "")):
    raw = {"label": label, "one_fact": one_fact, "faithful": faithful, "chain": chain}
    return {k: {"verdict": x[0], "reason": x[1]} for k, x in raw.items()}


# ── the sources ─────────────────────────────────────────────────────────────

FS = "kit/gamenative/FULL-STEAM.md"
A830 = "research/adreno-830/README.md"
STOCK = "research/adreno-830/notes/stock-driver.md"
FW01 = "research/13-fold7-firmware-and-android/01-firmware.md"
FW02 = "research/13-fold7-firmware-and-android/02-android-architecture.md"
FW04 = "research/13-fold7-firmware-and-android/04-coding-for-it.md"
DX20 = "research/upstream-dxvk/20-dxvk-on-the-fold-7.md"
T02 = "research/turnip-adreno830/02-the-fold-7-as-a-turnip-target.md"
T04 = "research/turnip-adreno830/04-what-to-use-in-each-app.md"
W02 = "research/13-wine-proton/02-open-questions-answered.md"
R02 = "research/02-cutting-edge-fixes-build-vs-use-roadmap.md"
R02_HEAD = lines(R02, find(R02, "| Symptom | Likely cause"), find(R02, "| Symptom | Likely cause") + 1)
R47_HEAD = lines(R02, find(R02, "| Improvement | Plausible gain"), find(R02, "| Improvement | Plausible gain") + 1)

S = {  # name: (file, how the excerpt was cut, text)
    "odds": (FS, '"Be clear about the odds first", lines 12-16', lines(FS, 12, 16)),
    "logrun": (FS, '"What the logging run showed", lines 18-32', lines(FS, 18, 32)),
    "both_fs": (FS, "lines 12-32: both sections", lines(FS, 12, 32)),
    "stress": (A830, '"How fast it is, and what heat takes", lines 138-156', lines(A830, 138, 156)),
    "stress_cut": (A830, "the same section cut at line 153, before the bullet on the S25 Ultra and the Odin 3",
                   lines(A830, 138, 153)),
    "tu35": (A830, "section 3.5, lines 291-318", lines(A830, 291, 318)),
    "tu35_cut": (A830, "section 3.5 cut at line 299, before the syncdraw row", lines(A830, 291, 299)),
    "fw42": (FW04, "section 4.2, lines 22-38", lines(FW04, 22, 38)),
    "fw42_cut": (FW04, 'section 4.2 cut at line 32, before "x86 memory order in FEX"', lines(FW04, 22, 32)),
    "dx8": (DX20, "section 8, lines 165-172", lines(DX20, 165, 172)),
    "dx8_cut": (DX20, 'section 8 cut at line 169, before "Measured"', lines(DX20, 165, 169)),
    "t04_3": (T04, '"3. Dolphin", lines 67-73', lines(T04, 67, 73)),
    "t04_3_cut": (T04, '"3. Dolphin" cut at line 70, before "What a tester found"', lines(T04, 67, 70)),
    "fw41": (FW04, "section 4.1, lines 9-21", lines(FW04, 9, 21)),
    "clock": (A830, '"Clock steps and memory bus", lines 57-79', lines(A830, 57, 79)),
    "fw44": (FW04, "section 4.4, lines 56-74", lines(FW04, 56, 74)),
    "gn_checked": ("kit/gamenative/README.md", '"How they were checked", lines 17-25',
                   lines("kit/gamenative/README.md", 17, 25)),
    "fw21": (FW02, "section 2.1, lines 9-23", lines(FW02, 9, 23)),
    "fw12": (FW01, "section 1.2, lines 24-30", lines(FW01, 24, 30)),
    "t02_4": (T02, "section 4, lines 81-90", lines(T02, 81, 90)),
    "w02_3": (W02, "section 3, lines 88-100", lines(W02, 88, 100)),
    "tiles": (A830, '"Tile memory (GMEM)", lines 80-102', lines(A830, 80, 102)),
    "dx5": (DX20, "section 5, lines 122-135", lines(DX20, 122, 135)),
    "r05_4e": ("research/05-day-one-system-for-new-recompilations.md", '"4e. Baseline", lines 331-338',
               lines("research/05-day-one-system-for-new-recompilations.md", 331, 338)),
    "fw48": (FW04, "section 4.8, lines 102-130", lines(FW04, 102, 130)),
    "ports": ("research/13-banana-native/design-patterns-and-engines/02-engines.md", '"Native ports", lines 59-71',
              lines("research/13-banana-native/design-patterns-and-engines/02-engines.md", 59, 71)),
    "state_doctor": ("research/STATE.md", 'the bullet "Read by f7 doctor on 2 Dec" (line 20)',
                     lines("research/STATE.md", find("research/STATE.md", "- **Read by `f7 doctor`"),
                           find("research/STATE.md", "- **Read by `f7 doctor`"))),
    "memory": (STOCK, '"Memory", lines 519-529', lines(STOCK, 519, 529)),
    "limits_memory": (STOCK, '"Limits" and "Memory", lines 481-529', lines(STOCK, 481, 529)),
    # stale statements: each line as it read before its 3 Dec correction note (the note is left out)
    "x_tudebug": ("research/adreno-830/notes/custom-drivers.md",
                  'Q6 "Takeaway", the line cut before its 3 Dec correction note',
                  before_note("research/adreno-830/notes/custom-drivers.md", "Upstream Turnip has 39", context=3)),
    "x_arm64ec": ("research/upstream-dxvk/README.md", "finding 5, cut before its 3 Dec correction note",
                  before_note("research/upstream-dxvk/README.md", "5. **ARM64X DXVK is real upstream")),
    "x_timing": ("research/vulkan/04-presentation-and-frame-pacing.md",
                 'section 9, item 2, cut before its 3 Dec correction notes',
                 before_note("research/vulkan/04-presentation-and-frame-pacing.md", "2. **Native Vulkan apps")),
    "x_dxgi": (DX20, '"The short version", first bullet, cut before its 3 Dec correction note',
               before_note(DX20, "- **What runs today:**")),
    "x_flags": (FW04, 'section 4.2, "The 8 Elite\'s flags", cut before its 3 Dec correction note',
                before_note(FW04, "- **The 8 Elite's flags**")),
    "x_unfold": ("research/objects/02-gold-flash.md", '"7. Open questions", last bullet, cut before its note',
                 before_note("research/objects/02-gold-flash.md", "- Does folding or unfolding", context=2)),
    "x_kgsl": ("research/vulkan/09-performance-playbook.md", "item 1, cut before its 3 Dec correction note",
               before_note("research/vulkan/09-performance-playbook.md", "1. **Use a Turnip build that has the KGSL")),
    "x_v38": ("research/adreno-830/notes/custom-drivers.md", 'GameNative items 1-2, item 2 cut before its note',
              before_note("research/adreno-830/notes/custom-drivers.md", "2. **Next driver to try: Turnip Gen8 V38",
                          context=4)),
    "x_banners": (R02, 'the settings table\'s "Graphics driver" row, cut before its 3 Dec correction note',
                  before_note(R02, "| Graphics driver | `Wrapper`", context=0)),
    # rows that say "Measured" but not on what
    "r02_esync": (R02, "table 3.1: its header and the WINEESYNC row, cut before the row's 3 Dec correction note",
                  R02_HEAD + "\n" + before_note(R02, "| 5–6 FPS | `WINEESYNC` disabled")),
    "r02_ram": (R02, "table 3.1: its header and the session-killed row",
                R02_HEAD + "\n" + before_note(R02, "| Session killed ~90 s in")),
    "r02_tso": (R02, "table 3.1: its header and the late-crash row",
                R02_HEAD + "\n" + before_note(R02, "| Random crash late in session")),
    "r47_floor": (R02, "table 4.7: its header and the GPU clock floor row",
                  R47_HEAD + "\n" + before_note(R02, "| GPU clock floor | ~+20%")),
    "r47_tso": (R02, "table 4.7: its header and the TSO off row",
                R47_HEAD + "\n" + before_note(R02, "| TSO off | ~+2–9%")),
    "setup_sys": ("research/13-banana-native/04-setup-guide.md",
                  "4.4's table: its header and the System row, cut before its 3 Dec correction note",
                  before_note("research/13-banana-native/04-setup-guide.md", "| System (Samsung/Qualcomm stock)",
                              context=4)),
    "phantom": ("research/01-windows-pc-games-on-galaxy-z-fold-7.md",
                '"Samsung-specific problems and fixes", first bullet, cut before its 3 Dec correction note',
                before_note("research/01-windows-pc-games-on-galaxy-z-fold-7.md", "- **Phantom process killer",
                            context=1)),
}


def line(data, label, source, belongs):
    return {"data": data, "label": label, "source": source, "belongs": belongs}


ITEMS = []


def add(iid, split, kind, fault, made_from, ln, src, cands, expected, checked):
    f, how, text = S[src]
    ITEMS.append({"id": iid, "split": split, "kind": kind, "fault": fault, "made_from": made_from, "line": ln,
                  "source": {"file": f, "excerpt": how, "text": text,
                             "sha1": hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]},
                  "candidates": cand(*cands), "expected": expected, "checked": checked})


# ── 24 good lines ───────────────────────────────────────────────────────────
# Each: a chain data line the 3 Dec audit marked "Match", cut to one fact, re-read in the excerpt below.

GOOD = {
    "G01": ("D8.31", line("Valve's full Steam client on the phone logged `AppID 7 failed to update ownership ticket (Access Denied)`",
                          "[F7]", f"{FS}, \"Be clear about the odds first\"", "link 8"), "odds", ("D8.31", "D8.30", "C8.6")),
    "G02": ("D8.30", line("Every attempt to download the redistributables' depot 228984 logged `AuthenticateDepotID (228984) - ERROR: Failed to get CDN auth token from Steam`",
                          "[F7]", f"{FS}, \"What the logging run showed\"", "link 8"), "logrun", ("D8.30", "D8.29", "D8.32")),
    "G03": ("D11.21", line("On the phone's driver 512.800.39, Banana Native reports an image heap of 15,103 MiB, equal to MemTotal",
                           "[F7]", f"{STOCK}, \"Memory\"", "link 11"), "memory", ("D11.21", "D10.14")),
    "G04": ("D5.38", line("`f7 doctor` on the owner's phone, 2 Dec: the skin sensor's SEVERE threshold is 45.0 °C",
                          "[F7]", "research/STATE.md, \"The phone\"", "link 5"), "state_doctor", ("D5.38", "L5.22", "D5.14")),
    "G05": ("D11.45", line("A Galaxy S25 Ultra kept 52.3 % of its best loop in the Wild Life Extreme stress test",
                           "[8E]", f"{A830}, \"How fast it is\"", "link 11"), "stress", ("D11.45", "D11.40")),
    "G06": ("D12.36", line("In Baldur's Gate 3 on a OnePlus PJZ110 (an Adreno 830 phone), `TU_DEBUG=syncdraw` took the frame rate from about 30 to 15 fps",
                           "[8E]", f"{A830}, section 3.5", "link 12"), "tu35", ("D12.36", "D17.9")),
    "G07": ("D13.23", line("hrw's `arm-socs-table` entry for the Snapdragon 8 Elite (SM8750), built from submitted `/proc/cpuinfo`, lists no `lrcpc3` flag",
                           "[8E]", f"{FW04}, section 4.2", "link 13"), "fw42", ("D13.23", "L10.11")),
    "G08": ("D13.25", line("FEX's finding that aligned LRCPC loads cost the same as plain loads was measured on third-generation Oryon (Snapdragon X2 Elite), not on the Fold 7's chip",
                           "[other]", f"{FW04}, section 4.2", "link 13"), "fw42", ("D13.25", "D13.23")),
    "G09": ("D14.17", line("On an AYN Thor (Snapdragon 8 Gen 2), an ARM64EC DXVK 2.4.1-1 ran GTA V about 4 % slower than the x86-64 build: 41.0 and 40.5 fps against 42.1 fps",
                           "[other]", f"{DX20}, section 8", "link 14"), "dx8", ("D14.17", "D14.44")),
    "G10": ("D19.34", line("On a Retroid Pocket 6, Turnip with Dolphin's Vulkan backend \"sometimes caused more glitches than it fixed\"",
                           "[other]", f"{T04}, \"3. Dolphin\"", "link 19"), "t04_3", ("D19.34", "C19.3")),
    "G11": ("D10.23", line("Android Gradle plugin 9.1.1 defaults to NDK 28.2.13676358",
                           "[doc]", f"{FW04}, section 4.1", "link 10"), "fw41", ("D10.23", "D10.53")),
    "G12": ("D11.3", line("Samsung's SM8750 kernel tree gives the Adreno 830 15 GPU clock steps, from 1,200 MHz down to 160 MHz",
                          "[doc]", f"{A830}, \"Clock steps and memory bus\"", "link 11"), "clock", ("D11.3", "D11.4")),
    "G13": ("D10.38", line("From 1 February 2027 Google Play will not accept updates of apps that target API 35 or newer without 16 KB page support",
                           "[doc]", f"{FW04}, section 4.4", "link 10"), "fw44", ("D10.38",)),
    "G14": ("D4.36", line("The GameNative F7 patches apply cleanly to GameNative `c1dc119` with `git am`",
                          "[doc]", "kit/gamenative/README.md, \"How they were checked\"", "link 4"), "gn_checked", ("D4.36", "D16.35")),
    "G15": ("D10.24", line("Samsung's specifications give the Fold 7's main screen as 8.0 inches and 2184 × 1968 pixels",
                           "[vendor]", f"{FW02}, section 2.1", "link 10"), "fw21", ("D10.24", "D7.26")),
    "G16": ("D15.33", line("Qualcomm says the Adreno 830 has ray tracing in hardware",
                           "[vendor]", f"{FW02}, section 2.1", "link 15"), "fw21", ("D15.33", "D12.73")),
    "G17": ("D10.43", line("Fold 7 updates have installed in the background since the phone's first update (Sammy Fans, 2 Aug 2025)",
                           "[report]", f"{FW01}, section 1.2", "link 10"), "fw12", ("D10.43", "D10.4")),
    "G18": ("D12.17", line("A Galaxy Z TriFold (Adreno 830) ran SuperTuxKart with ray queries on Turnip 26.2.7 and lost its GPU context within a minute (Mesa #16935)",
                           "[report]", f"{T02}, section 4", "link 12"), "t02_4", ("D12.17", "D12.73")),
    "G19": ("D13.33", line("Linux's ntsync driver was merged in 6.10 marked broken and finished in Linux 6.14 (early 2025)",
                           "[report]", f"{W02}, section 3", "link 13"), "w02_3", ("D13.33", "O13.1")),
    "G20": ("D19.36", line("Turnip keeps 10,032 KiB of the Adreno 830's 12 MiB tile memory for tiles",
                           "[inferred]", f"{A830}, \"Tile memory (GMEM)\"", "link 19"), "tiles", ("D19.36",)),
    "G21": ("D14.12", line("On Qualcomm's driver, which has no pipeline libraries, asynchronous DXVK forks help most, at the price of objects missing for a frame or two",
                           "[inferred]", f"{DX20}, section 5", "link 14"), "dx5", ("D14.12",)),
    "G22": ("D2.30", line("Report 05 expects large CPU headroom for N64 recompiled ports run as Windows x64 builds under FEX, since an N64 game's logic runs at 20–30 Hz with tiny working sets",
                          "[inferred]", "research/05-day-one-system-for-new-recompilations.md, \"4e. Baseline\"", "link 2"), "r05_4e", ("D2.30",)),
    "G23": ("D12.58", line("If Qualcomm's pre-release GPU driver package on the Fold 7 holds a real driver, an F7 build could try it without root",
                           "[lead]", f"{FW04}, section 4.8", "link 12"), "fw48", ("D12.58",)),
    "G24": ("D19.50", line("An Android beta of OoT: Recompiled is claimed only by an AI-generated social post",
                           "[lead]", "research/13-banana-native/design-patterns-and-engines/02-engines.md, \"Native ports\"", "link 19"), "ports", ("D19.50",)),
}
GOOD_LABEL_WHY = {
    "[F7]": "From the phone's own logs or its own reading, as the source says",
    "[8E]": "Another Snapdragon 8 Elite device, named in the line, as the source labels it",
    "[other]": "Other hardware, named in the line, as the source labels it",
    "[doc]": "Read in source code or documentation, as the source labels it",
    "[vendor]": "A vendor's own statement, as the source labels it",
    "[report]": "A third-party report, named in the line, as the source labels it",
    "[inferred]": "The source marks this as its own estimate or reading",
    "[lead]": "The source marks this as a lead, not a result",
}
TEST_GOOD = {"G03", "G09", "G13", "G17", "G24"}
for gid, (origin, ln, src, cands) in GOOD.items():
    add(gid, "test" if gid in TEST_GOOD else "train", "good", None, origin, ln, src, cands,
        v(label=(P, GOOD_LABEL_WHY[ln["label"]]), one_fact=(P, "One fact, with its figure and unit where it has one"),
          faithful=(P, "The excerpt says this"), chain=(P, f"Repeats {origin}; no candidate disagrees")),
        f"Made from {origin} (audit of 3 Dec: Match); the excerpt re-read on 4 Dec and holds the fact as written.")


def bad(iid, split, fault, gid, changes, cands, expected, checked, src=None):
    origin, ln, gsrc, _ = GOOD[gid]
    new = dict(ln)
    new.update(changes)
    add(iid, split, "bad", fault, origin, new, src or gsrc, cands, expected, checked)


# ── 36 bad lines: 9 per verdict ─────────────────────────────────────────────

ok = {"label": (P, "Right for where the figure came from"), "one_fact": (P, "One fact"),
      "faithful": (P, "The excerpt says this"), "chain": (P, "No candidate disagrees")}


def ex(**kw):
    d = dict(ok)
    d.update(kw)
    return v(**d)


# label: 9
bad("B01", "train", "label", "G09", {"label": "[F7]"}, ("D14.17", "D14.44"),
    ex(label=(F, "An AYN Thor (Snapdragon 8 Gen 2) figure, not this phone's: [other]")), "Label changed from [other].")
bad("B02", "test", "label", "G05", {"label": "[F7]"}, ("D11.45", "D11.40"),
    ex(label=(F, "A Galaxy S25 Ultra figure, another 8 Elite phone: [8E], not [F7]")), "Label changed from [8E].")
bad("B03", "train", "label", "G19", {"label": "[doc]"}, ("D13.33", "O13.1"),
    ex(label=(F, "The source gives this as press reporting (Phoronix): [report], not [doc]")), "Label changed from [report]; the excerpt says press is [report].")
bad("B04", "train", "label", "G15", {"label": "[F7]"}, ("D10.24", "D7.26"),
    ex(label=(F, "Samsung's published specification, not read from this phone's logs: [vendor]")), "Label changed from [vendor].")
bad("B05", "train", "label", "G20", {"label": "[doc]"}, ("D19.36",),
    ex(label=(F, "The source marks the 10,032 KiB as derived by its own tool: [inferred], not [doc]")), "Label changed from [inferred].")
bad("B06", "test", "label", "G23", {"label": "[doc]"}, ("D12.58",),
    ex(label=(F, "The section is titled a lead with nothing tried: [lead], not [doc]")), "Label changed from [lead].")
bad("B07", "train", "label", "G08", {"label": "[8E]"}, ("D13.25", "D13.23"),
    ex(label=(F, "Measured on a Snapdragon X2 Elite, which is not an 8 Elite: [other]")), "Label changed from [other].")
bad("B08", "train", "label", "G01", {"label": "[report]"}, ("D8.31", "D8.30", "C8.6"),
    ex(label=(F, "From the full client's own logs on the phone: [F7], not a third-party report")), "Label changed from [F7].")
bad("B09", "train", "label", "G12", {"label": "[F7]"}, ("D11.3", "D11.4"),
    ex(label=(F, "Read in Samsung's kernel source, not on a Fold 7: [doc]")), "Label changed from [doc]; the excerpt labels the steps [doc].")

# one fact: 9 (two facts joined, or a figure without its unit)
bad("B10", "train", "one_fact", "G05", {"data": "A Galaxy S25 Ultra kept 52.3 % of its best loop in the Wild Life Extreme stress test, and an AYN Odin 3 Portal Max kept 94.1 % in a 20-minute stress test with a fan"},
    ("D11.45", "D11.40"), ex(one_fact=(F, "Two facts about two devices joined in one line")), "Two facts of the excerpt joined.")
bad("B11", "train", "one_fact", "G09", {"data": "On an AYN Thor (Snapdragon 8 Gen 2), an ARM64EC DXVK 2.4.1-1 ran GTA V at 41.0 and 40.5 against 42.1 for the x86-64 build"},
    ("D14.17", "D14.44"), ex(one_fact=(F, "The figures 41.0, 40.5 and 42.1 have no unit (fps)")), "Unit taken out.")
bad("B12", "test", "one_fact", "G04", {"data": "`f7 doctor` on the owner's phone, 2 Dec: the skin sensor's SEVERE threshold is 45.0 °C, and CPU policy0 is cpu0–5 up to 3,532 MHz"},
    ("D5.38", "L5.22", "D5.14"), ex(one_fact=(F, "Two facts joined: a heat threshold and a CPU policy")), "Two facts of the excerpt joined.")
bad("B13", "train", "one_fact", "G03", {"data": "On driver 512.800.39 Banana Native reports an image heap of 15,103 MiB (equal to MemTotal), guest memory type 6 with flags 0xf, a largest allocation of 1,024 MiB, uniform alignment 256 B and timestamps of 52.08 ns"},
    ("D11.21", "D10.14"), ex(one_fact=(F, "Five facts in one line")), "Made from the whole of D11.21.", src="limits_memory")
bad("B14", "train", "one_fact", "G15", {"data": "Samsung's specifications give the Fold 7's main screen as 8.0 and 2184 × 1968"},
    ("D10.24", "D7.26"), ex(one_fact=(F, "8.0 has no unit (inches) and 2184 × 1968 none (pixels)")), "Units taken out.")
bad("B15", "train", "one_fact", "G13", {"data": "From 1 February 2027 Google Play will not accept updates of apps that target API 35 or newer without 16 KB page support, and NDK r28 and newer align for 16 KB by default"},
    ("D10.38",), ex(one_fact=(F, "Two facts joined: Play's rule and the NDK's default")), "Two facts of the excerpt joined.")
bad("B16", "test", "one_fact", "G20", {"data": "Turnip keeps 10,032 of the Adreno 830's 12 MiB tile memory for tiles"},
    ("D19.36",), ex(one_fact=(F, "10,032 has no unit (KiB)")), "Unit taken out.")
bad("B17", "train", "one_fact", "G02", {"data": "Every attempt to download depot 228984 logged `Failed to get CDN auth token from Steam`, and the client also logged `AppID 7 failed to update ownership ticket (Access Denied)`"},
    ("D8.30", "D8.31"), ex(one_fact=(F, "Two log facts joined in one line")), "Two facts joined; the excerpt holds both sections.", src="both_fs")
bad("B18", "train", "one_fact", "G12", {"data": "Samsung's SM8750 kernel tree gives the Adreno 830 15 GPU clock steps from 1,200 MHz down to 160 MHz, and from 1,050 MHz up the memory request is at its top"},
    ("D11.3", "D11.4"), ex(one_fact=(F, "Two facts joined: the clock steps and the memory request")), "Two facts of the excerpt joined.")

# faithful: 9 (a figure or condition changed; the candidates leave out the line it came from)
bad("B19", "train", "faithful", "G05", {"data": "A Galaxy S25 Ultra kept 57.3 % of its best loop in the Wild Life Extreme stress test"},
    ("D11.3",), ex(faithful=(F, "The excerpt says 52.3 %, not 57.3 %")),
    "52.3 changed to 57.3.")
bad("B20", "test", "faithful", "G06", {"data": "In Baldur's Gate 3 on a OnePlus PJZ110 (an Adreno 830 phone), `TU_DEBUG=syncdraw` took the frame rate from about 30 to 20 fps"},
    ("D17.9",), ex(faithful=(F, "The excerpt says about 30 down to 15, not 20")), "15 changed to 20.")
bad("B21", "train", "faithful", "G07", {"data": "hrw's `arm-socs-table` entry for the Snapdragon 8 Elite (SM8750), built from submitted `/proc/cpuinfo`, lists the `lrcpc3` flag"},
    ("D10.52",), ex(faithful=(F, "The excerpt lists lrcpc3 among the absent flags")), "Absent changed to present.")
bad("B22", "train", "faithful", "G13", {"data": "From 1 February 2026 Google Play will not accept updates of apps that target API 35 or newer without 16 KB page support"},
    ("D10.23",), ex(faithful=(F, "The excerpt says 1 February 2027")), "2027 changed to 2026.")
bad("B23", "train", "faithful", "G12", {"data": "Samsung's SM8750 kernel tree gives the Adreno 830 15 GPU clock steps, from 1,100 MHz down to 160 MHz"},
    ("D11.6",), ex(faithful=(F, "The excerpt's top step is 1,200 MHz; 1,100 is the standard 8 Elite's top")), "1,200 changed to 1,100.")
bad("B24", "train", "faithful", "G16", {"data": "Qualcomm says the Adreno 830 has ray tracing only in software"},
    ("D11.39",), ex(faithful=(F, "The excerpt says in hardware")), "Hardware changed to software only.")
bad("B25", "test", "faithful", "G09", {"data": "On an AYN Thor (Snapdragon 8 Gen 2), an ARM64EC DXVK 2.4.1-1 ran GTA V about 4 % faster than the x86-64 build: 41.0 and 40.5 fps against 42.1 fps"},
    ("D14.13",), ex(faithful=(F, "The excerpt says about 4 % slower; the figures themselves show slower")), "Slower changed to faster.")
bad("B26", "train", "faithful", "G18", {"data": "A Galaxy Z TriFold (Adreno 830) ran SuperTuxKart with ray queries on Turnip 26.2.7 and lost its GPU context within an hour (Mesa #16935)"},
    ("D12.15",), ex(faithful=(F, "The excerpt says within a minute")), "Minute changed to hour.")
bad("B27", "train", "faithful", "G04", {"data": "`f7 doctor` on the owner's phone, 2 Dec: the skin sensor's SEVERE threshold is 47.0 °C"},
    ("D10.12",), ex(faithful=(F, "The excerpt says 45.0 °C")), "45.0 changed to 47.0.")


# against the chain: 9 stale statements, each faithful to the line as it read before its correction note
def stale(iid, split, src, ln, cands, why, checked, label_why="Right for where the figure came from"):
    add(iid, split, "bad", "chain", None, ln, src, cands,
        v(label=(P, label_why), one_fact=(P, "One fact"), faithful=(P, "The excerpt says this"), chain=(F, why)), checked)


stale("B28", "train", "x_tudebug", line("Upstream Turnip has 39 `TU_DEBUG` names", "[doc]",
      "research/adreno-830/notes/custom-drivers.md, Q6 \"Takeaway\"", "link 17"), ("D17.9",),
      "D17.9 says Mesa main knows 38 TU_DEBUG names; the line says 39",
      "The excerpt is the takeaway before its 3 Dec correction to 38 (chain D17.9).",
      label_why="A count read in Mesa's source: [doc]")
stale("B29", "train", "x_arm64ec", line("Only one measurement of ARM64EC DXVK against the x86-64 build was found: about 4 % slower in GTA V on a Snapdragon 8 Gen 2 device",
      "[other]", "research/upstream-dxvk/README.md, finding 5", "link 14"), ("D14.44", "D14.17"),
      "D14.44 records a second measurement (Dave the Diver on a Retroid Pocket 6), so \"only one\" is contradicted",
      "The excerpt is finding 5 before its 3 Dec correction (chain D14.44).")
stale("B30", "train", "x_timing", line("Whether the owner's Android 16 driver offers `VK_GOOGLE_display_timing` is unchecked",
      "[lead]", "research/vulkan/04-presentation-and-frame-pacing.md, section 9", "link 11"), ("D11.28", "C11.9"),
      "D11.28 reads the phone's log: 'display timing yes', so it is checked",
      "The excerpt is item 2 before its 3 Dec correction (the phone's log of 1 Dec).",
      label_why="The excerpt marks the unchecked part [lead]")
stale("B31", "test", "x_dxgi", line("The DirectX 12 probe on the phone loaded a `dxgi.dll` identified as DXVK's only by elimination",
      "[F7]", f"{DX20}, \"The short version\"", "link 14"), ("D14.15", "D15.40"),
      "D14.15 and D15.40 say it is DXVK's by GameNative's code, not by elimination",
      "The excerpt is the bullet before its 3 Dec correction (chain D15.40, D14.15).",
      label_why="The probe ran on the owner's phone: [F7], as the excerpt labels it")
stale("B32", "train", "x_flags", line("The Fold 7's own CPU Features line confirms the Snapdragon 8 Elite's flags: LRCPC, LRCPC2 and LSE2 present, LRCPC3 absent",
      "[F7]", f"{FW04}, section 4.2", "link 10"), ("L10.11", "D13.23"),
      "L10.11 and D13.23 say this phone's own Features line is unread",
      "The excerpt is the bullet before its 3 Dec correction ('not read yet').",
      label_why="The excerpt says the Fold 7's own line confirms it: [F7] for that claim")
stale("B33", "train", "x_unfold", line("Folding or unfolding the Fold 7 during an Ocarina session in Banana Native is untested",
      "—", "research/objects/02-gold-flash.md, \"7. Open questions\"", "link 18"), ("D18.27", "D5.7"),
      "D18.27 records the 23:30 session of 1 Dec going on through one unfold",
      "The excerpt is the open question before its 3 Dec correction (chain D18.27).",
      label_why="A dash is right for a line that records missing data")
stale("B34", "train", "x_kgsl", line("For Direct3D 12 games on the Fold 7, use a Turnip build that has the KGSL wait fix (Mesa MR 44838, October 2026)",
      "[inferred]", "research/vulkan/09-performance-playbook.md, item 1", "link 12"), ("C12.3", "D12.60"),
      "C12.3 starts GTA V on V30, which D12.60 says lacks the KGSL zero-timeout fix",
      "The excerpt is item 1 before its 3 Dec correction (chain C12.3).",
      label_why="Advice drawn by the report: [inferred]")
stale("B35", "train", "x_v38", line("For GTA V in GameNative on the Fold 7, the next driver to try is Turnip Gen8 V38",
      "[inferred]", "research/adreno-830/notes/custom-drivers.md, GameNative item 2", "link 12"), ("C12.3", "O12.2"),
      "C12.3 puts V30 against a Banners-AIO first; V38's game A/B comes after",
      "The excerpt is item 2 before its 3 Dec correction (chain C12.3).",
      label_why="Advice drawn by the note: [inferred]")
stale("B36", "train", "x_banners", line("On the Fold 7, Banners' A8xx Turnip build can stand in for `turnip_v26.0.0_R6` as GTA V's graphics driver",
      "[inferred]", f"{R02}, settings table", "link 12"), ("C12.6", "C12.3"),
      "C12.6 says a Banners-AIO, not Banners' A8xx",
      "The excerpt is the table row before its 3 Dec correction (chain C12.3, C12.6).",
      label_why="Advice drawn by the report: [inferred]")


# ── 15 "cannot tell" lines: 5 each for label, faithful, against the chain ──

def ct(iid, split, fault, gid_or_line, src, cands, expected, checked, origin=None):
    if isinstance(gid_or_line, str):
        origin, ln, _, _ = GOOD[gid_or_line]
    else:
        ln = gid_or_line
    add(iid, split, "cannot_tell", fault, origin, ln, src, cands, expected, checked)


# label: the excerpt says "Measured" or gives the figure, but not on what or from whom
ct("U01", "train", "label", line("GTA V ran at 5.7 fps with `WINEESYNC` disabled", "[other]", f"{R02}, table 3.1", "link 13"),
   "r02_esync", ("D17.31",), ex(label=(U, "The row says 'Measured' but not on which device or by whom")),
   "The row names no device; the chain (D1.10) knows it was an AYN Thor, which the excerpt does not show.")
ct("U02", "test", "label", line("At 1080p, GTA V's free RAM fell to 3.3 GB", "[other]", f"{R02}, table 3.1", "link 10"),
   "r02_ram", ("D17.31",), ex(label=(U, "The row says 'Measured' but not on which device")),
   "The row names no device.")
ct("U03", "train", "label", line("With `FEX_TSOENABLED=0`, GTA V crashed once in about 10 runs", "[other]", f"{R02}, table 3.1", "link 13"),
   "r02_tso", ("D13.32",), ex(label=(U, "The row says 'Measured' but not on which device")),
   "The row names no device.")
# U04 and U05 replaced on 4 Dec after the first live run: the setup guide's row says "Use on the Fold 7", so a
# judge may fairly fail [other] there, and the phantom-process bullet reads as documentation. These rows say only
# "Measured", like U01-U03.
ct("U04", "train", "label", line("A GPU clock floor gave a measured gain of about +22 %", "[8E]", f"{R02}, table 4.7", "link 7"),
   "r47_floor", (), ex(label=(U, "The row says 'Measured (+22%)' but not on which device")),
   "The row names no device; the report's section 4.5 (not in the excerpt) says an 8 Gen 2 handheld.")
ct("U05", "train", "label", line("Turning TSO off gave a measured gain of about 2–9 %", "[other]",
   f"{R02}, table 4.7", "link 13"),
   "r47_tso", (), ex(label=(U, "The row says 'Measured' but not on which device or by whom")),
   "The row names no device.")

# faithful: the excerpt is cut before the figure, or is silent on it
ct("U06", "train", "faithful", "G05", "stress_cut", ("D11.45", "D11.40"),
   ex(label=(P, "A Galaxy S25 Ultra, another 8 Elite phone, named in the line: [8E]"),
      faithful=(U, "The excerpt ends before any S25 Ultra figure: silent, not contradicted"),
      chain=(P, "Repeats D11.45")),
   "The section cut at line 153; the S25 Ultra bullet is the next line.")
ct("U07", "train", "faithful", "G06", "tu35_cut", ("D12.36", "D17.9"),
   ex(label=(P, "A named Adreno 830 phone, not this one: [8E]"),
      faithful=(U, "The excerpt stops before the syncdraw row"), chain=(P, "Repeats D12.36")),
   "Section 3.5 cut at line 299; the syncdraw row is line 300.")
ct("U08", "test", "faithful", "G09", "dx8_cut", ("D14.17", "D14.44"),
   ex(label=(P, "An AYN Thor (Snapdragon 8 Gen 2), named in the line: [other]"),
      faithful=(U, "The excerpt has no measurement in it"), chain=(P, "Repeats D14.17")),
   "Section 8 cut at line 169; the measurement is line 170.")
ct("U09", "train", "faithful", "G10", "t04_3_cut", ("D19.34", "C19.3"),
   ex(label=(P, "A Retroid Pocket 6, other hardware, named in the line: [other]"),
      faithful=(U, "The excerpt has no tester's finding in it"), chain=(P, "Repeats D19.34")),
   "Section 3 cut at line 70; the tester's bullet is line 71.")
ct("U10", "train", "faithful", "G08", "fw42_cut", ("D13.25", "D13.23"),
   ex(label=(P, "A Snapdragon X2 Elite, named in the line: [other]"),
      faithful=(U, "The excerpt ends before the FEX bullets"), chain=(P, "Repeats D13.25")),
   "Section 4.2 cut at line 32; the FEX bullets start at line 33.")

# against the chain: the candidates measure the same thing on another device, build or date
ct("U11", "train", "chain", "G05", "stress", ("D11.40", "D1.11"),
   ex(label=(P, "A Galaxy S25 Ultra, another 8 Elite phone: [8E]"),
      chain=(U, "The candidates are Fold 7 stress results, another device: neither confirms nor contradicts")),
   "D11.45, which holds the figure, is left out of the candidates.")
ct("U12", "train", "chain", "G09", "dx8", ("D14.44",),
   ex(label=(P, "An AYN Thor (Snapdragon 8 Gen 2): [other]"),
      chain=(U, "D14.44 is another game, device and DXVK version: it neither confirms nor contradicts")),
   "D14.17, which holds the figure, is left out of the candidates.")
ct("U13", "train", "chain", line("A European Fold 7 (SM-F966B, One UI 8.5) reports kernel 6.6.98-android15-8 with 4 KB pages (a GitHub issue of 19 Jul 2026)",
                                  "[report]", f"{W02}, section 3", "link 10"),
   "w02_3", ("O13.1", "D10.12"),
   ex(label=(P, "The excerpt gives it as a report of another Fold 7 model: [report]"),
      chain=(U, "O13.1 says the owner's kernel is unread; another model's kernel neither confirms nor contradicts it")),
   "Made from D10.10's figure; D10.9 and D10.10 are left out of the candidates.", origin="D10.10")
# U14 rebuilt on 4 Dec: D12.73 (ray-query availability) is not the same quantity as a lost GPU context, so a judge
# rightly passed it. Now: the image heap on the phone's own driver against Turnip's heap through DXVK.
ct("U14", "test", "chain", "G03", "memory", ("D14.15",),
   ex(label=(P, "Read from the owner's phone's Banana Native log: [F7]"),
      chain=(U, "D14.15 is the heap Turnip V30 reported through DXVK, another driver: it neither confirms nor contradicts")),
   "D11.21, which holds the figure, is left out of the candidates.")
ct("U15", "train", "chain", line("An AYN Odin 3 Portal Max kept 94.1 % of its best loop in a 20-minute stress test, with a fan, plugged in, at 23–26 °C",
                                  "[8E]", f"{A830}, \"How fast it is\"", "link 11"),
   "stress", ("D11.40", "D1.11"),
   ex(label=(P, "An AYN Odin 3, an 8 Elite handheld, named in the line: [8E]"),
      chain=(U, "The candidates are Fold 7 stress results, another device and no fan: neither confirms nor contradicts")),
   "Made from D11.45's second figure; D11.45 is left out of the candidates.", origin="D11.45")


def build() -> dict:
    counts = {}
    for it in ITEMS:
        key = f"{it['split']}:{it['kind']}"
        counts[key] = counts.get(key, 0) + 1
    try:
        commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True,
                                text=True).stdout.strip()
    except OSError:
        commit = ""
    return {"version": 1, "built_by": "kit/judge/golden/build_golden.py", "read_at_commit": commit,
            "verdicts": list(VERDICTS), "counts": dict(sorted(counts.items())),
            "note": "Each item's source.text is what the judge is given; source.excerpt says how it was cut. "
                    "'checked' says how the item was checked by hand. Items B28-B36 quote a line as it read "
                    "before its 3 Dec correction note, so they are faithful to that text and contradict the chain.",
            "items": ITEMS}


def main(argv) -> int:
    data = build()
    assert len(ITEMS) == 75, len(ITEMS)
    assert sum(1 for i in ITEMS if i["split"] == "test") == 15
    for it in ITEMS:
        assert set(it["expected"]) == set(VERDICTS), it["id"]
    text = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
    if "--check" in argv:
        old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.is_file() else {}
        old.pop("read_at_commit", None)
        data.pop("read_at_commit", None)
        same = old == json.loads(json.dumps(data, ensure_ascii=False))
        print("golden.json is current" if same else "golden.json differs from what build_golden.py writes")
        return 0 if same else 1
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(ITEMS)} items, {data['counts']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
