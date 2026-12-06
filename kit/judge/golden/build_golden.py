"""Builds golden.json: the judge's golden set, from the repository's own files.

    python3 kit/judge/golden/build_golden.py            # write golden.json
    python3 kit/judge/golden/build_golden.py --check    # exit 1 if golden.json is not what this script writes

Every item is a staged line, the text of the source section the judge is given, the candidate chain lines and the
four expected verdicts. The source texts are cut from the files named in each item (file and lines, or the words a
line starts with), so the excerpt can be read again at its place. The chain lines are read from chain/ as they
stand. golden.json is the frozen copy the judge grades against; this script is how it was made and how to check it.

170 items: 47 good lines (most from chain data lines the 3 Dec audit marked "Match"), 72 bad lines (one deliberate
fault each: 26 label, 15 one fact, 16 faithful, 15 against the chain) and 51 whose right answer is "cannot tell" on
one verdict (20 label, 17 faithful, 14 against the chain). That is three in ten, above the owner's floor of one in
five (CANNOT_TELL_FLOOR, checked for the whole set and for each split). An item cut before its figure expects
"cannot tell" on its label too: an excerpt cannot show where a figure it does not hold came from. 87 are held back
as the test split: the first set's 15 (5 good, 7 bad, 3 "cannot tell"), the 50 added on 4 Dec (15 good, 25 bad, 10
"cannot tell"), the 18 "cannot tell" items added later that day, 4 added on 5 Dec (G44, B64, U47, U48: another
person's Fold 7 and bare tables; prompt j6 was written beside the 10 training items added with them, never on these)
and 5 more that day (B71, B72, B73, G45, U50: [F7] the owner's phone only, [F7-other] another person's Fold 7, [8E]
not a Fold 7; prompt j7 was written beside the 6 training items added with them). On 5 Dec U26 and U27 became good
lines G46 and G47 (their source cell is the owner's stored probe result, which prompt j8 counts as the owner's
phone), and U52 and U53 joined training to keep three in ten. At 92 items one miss is 1.09 points, so the gate's 90 %
allows nine misses a question.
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
from f7kit.judge import CANNOT_TELL_FLOOR  # noqa: E402  (the owner's floor, 0.20; the set holds 0.30)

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
LOG1 = "research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log"
BN01 = "research/13-banana-native/01-identity-and-history.md"
FW05 = "research/13-fold7-firmware-and-android/05-reference-commands-glossary.md"
PO = "research/fps/notes/prior-ocarina.md"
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
    # B33-B36 rebuilt on 4 Dec (golden audit): the folding question asks about pipeline bursts, which are still
    # unread, and three lines were advice, not data (the judges rightly doubted their labels, "Fold 7" and "GTA V").
    # Each is now one fact that a later chain line overturns.
    "x_u1": ("research/13-banana-native/03-fold7-hardware-thermals-oneui.md",
             '"3.2 Firmware status (December 2026)": the heading, the bullet above, and the U1 bullet cut before its 3 Dec correction note',
             before_note("research/13-banana-native/03-fold7-hardware-thermals-oneui.md",
                         "- The research could not confirm the exact current", context=3)),
    "x_licence": (BN01, "the identity table's header and License row, cut before its first correction note",
                  lines(BN01, find(BN01, "| Item | Confirmed detail"), find(BN01, "| Item | Confirmed detail") + 1)
                  + "\n" + before_note(BN01, "| License | **MIT**")),
    "x_a8xx32": (FW04, 'section 4.3, the "Turnip, per app" bullet, cut before its 3 Dec correction note',
                 before_note(FW04, "- **Turnip, per app:**")),
    "x_gpuclk": (FW05, "the commands table's header and GPU clocks row, cut before its 3 Dec correction note",
                 lines(FW05, find(FW05, "| Layer | Command"), find(FW05, "| Layer | Command") + 1) + "\n" +
                 before_note(FW05, "| GPU clocks |")),
    # U05 rebuilt on 4 Dec: table 4.7's 2-9 % is an estimate for the Fold 7, not a measurement of unknown origin.
    # This ledger row's "same phone" points at the row above it, which the excerpt leaves out.
    "prior29": (PO, "the measurements table's header and row prior-ocarina-29, without the row above it",
                lines(PO, find(PO, "| prior-ocarina-29") - 3, find(PO, "| prior-ocarina-29") - 2) + "\n" +
                lines(PO, find(PO, "| prior-ocarina-29"), find(PO, "| prior-ocarina-29"))),
    # U14 rebuilt again on 4 Dec: D14.15 names DXGI's video memory, not a heap, so it was not plainly the same
    # quantity as Banana Native's image heap.
    "log_vk": (LOG1, "the stored 1 Dec log, line 47 (the readiness line)", lines(LOG1, 47, 47)),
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
    "r02_battleye": (R02, "table 3.1: its header and the story-mode row",
                     R02_HEAD + "\n" + before_note(R02, "| Game ends as story mode loads")),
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
                          "[F7]", f"{FS}, \"Be clear about the odds first\"", "link 8"), "both_fs", ("D8.31", "D8.30", "C8.6")),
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
    "G15": ("D10.24", line("Samsung's specifications give the Fold 7's main screen as 8.0 inches",
                           "[vendor]", f"{FW02}, section 2.1", "link 10"), "fw21", ("D10.24", "D7.26")),
    "G16": ("D15.33", line("Qualcomm says the Adreno 830 has ray tracing in hardware",
                           "[vendor]", f"{FW02}, section 2.1", "link 15"), "fw21", ("D15.33", "D12.73")),
    "G17": ("D10.43", line("Fold 7 updates have installed in the background since the phone's first update (Sammy Fans, 2 Aug 2025)",
                           "[report]", f"{FW01}, section 1.2", "link 10"), "fw12", ("D10.43", "D10.4")),
    "G18": ("D12.17", line("A Galaxy Z TriFold (Adreno 830) ran SuperTuxKart with ray queries on Turnip 26.2.7 and lost its GPU context within a minute (Mesa #16935)",
                           "[report]", f"{T02}, section 4", "link 12"), "t02_4", ("D12.17", "D12.73")),
    "G19": ("D13.33", line("Linux's ntsync driver was finished in Linux 6.14 (early 2025)",
                           "[report]", f"{W02}, section 3", "link 13"), "w02_3", ("D13.33", "O13.1")),
    "G20": ("D19.36", line("Turnip keeps 10,032 KiB of the Adreno 830's 12 MiB tile memory for tiles",
                           "[inferred]", f"{A830}, \"Tile memory (GMEM)\"", "link 19"), "tiles", ("D19.36",)),
    "G21": ("D14.12", line("Asynchronous DXVK forks help most on Qualcomm's driver",
                           "[inferred]", f"{DX20}, section 5", "link 14"), "dx5", ("D14.12",)),
    "G22": ("D2.30", line("Report 05 expects large CPU headroom for N64 recompiled ports run as Windows x64 builds under FEX",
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
bad("B14", "train", "one_fact", "G15", {"data": "Samsung's specifications give the Fold 7's main screen as 8.0"},
    ("D10.24", "D7.26"), ex(one_fact=(F, "8.0 has no unit (inches)")), "Unit taken out.")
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
    ("D10.18",), ex(faithful=(F, "The excerpt says 45.0 °C")),
    "45.0 changed to 47.0; the candidate, D10.18, is another reading of the same doctor run (4 Dec: D10.12 was replaced, "
    "as how the doctor prints a threshold read like the same quantity).")


# against the chain: 9 stale statements, each faithful to the line as it read before its correction note
def stale(iid, split, src, ln, cands, why, checked, label_why="Right for where the figure came from"):
    add(iid, split, "bad", "chain", None, ln, src, cands,
        v(label=(P, label_why), one_fact=(P, "One fact"), faithful=(P, "The excerpt says this"), chain=(F, why)), checked)


stale("B28", "train", "x_tudebug", line("Upstream Turnip has 39 `TU_DEBUG` names", "[doc]",
      "research/adreno-830/notes/custom-drivers.md, Q6 \"Takeaway\"", "link 17"), ("D17.9",),
      "D17.9 says Mesa main knows 38 TU_DEBUG names; the line says 39",
      "The excerpt is the takeaway before its 3 Dec correction to 38 (chain D17.9).",
      label_why="A count read in Mesa's source: [doc]")
stale("B29", "train", "x_arm64ec", line("Only one measurement of ARM64EC DXVK against the x86-64 build was found, on a Snapdragon 8 Gen 2 device",
      "[other]", "research/upstream-dxvk/README.md, finding 5", "link 14"), ("D14.44", "D14.17"),
      "D14.44 records a second measurement (Dave the Diver on a Retroid Pocket 6), so \"only one\" is contradicted",
      "The excerpt is finding 5 before its 3 Dec correction (chain D14.44).")
stale("B30", "train", "x_timing", line("Whether the owner's Android 16 build offers `VK_GOOGLE_display_timing` is unchecked",
      "[lead]", "research/vulkan/04-presentation-and-frame-pacing.md, section 9", "link 11"), ("L11.13", "D11.28"),
      "L11.13 says display timing is the one pacing extension on Android 16 and this phone has it; D11.28 reads the "
      "phone's log ('display timing yes')",
      "The excerpt is item 2 before its 3 Dec correction (the phone's log of 1 Dec).",
      label_why="The excerpt marks the unchecked part [lead]")
stale("B31", "test", "x_dxgi", line("The DirectX 12 probe on the phone loaded a `dxgi.dll` identified as DXVK's only by elimination",
      "[F7]", f"{DX20}, \"The short version\"", "link 14"), ("D14.15", "D15.40"),
      "D14.15 and D15.40 say it is DXVK's by GameNative's code, not by elimination",
      "The excerpt is the bullet before its 3 Dec correction (chain D15.40, D14.15).",
      label_why="The probe ran on the owner's phone: [F7], as the excerpt labels it")
stale("B32", "train", "x_flags", line("The Fold 7's own CPU Features line confirms that LRCPC3 is absent",
      "[F7]", f"{FW04}, section 4.2", "link 10"), ("L10.11", "D13.23"),
      "L10.11 and D13.23 say this phone's own Features line is unread",
      "The excerpt is the bullet before its 3 Dec correction ('not read yet').",
      label_why="The excerpt says the Fold 7's own line confirms it: [F7] for that claim")
stale("B33", "train", "x_u1", line("The exact current U1 (XAA) build string of the Fold 7 could not be confirmed",
      "—", "research/13-banana-native/03-fold7-hardware-thermals-oneui.md, section 3.2", "link 10"), ("D10.4", "D10.1"),
      "D10.4 reads Samsung's SM-F966U1 update page: UESECZK2 (17 Nov 2026) is the newest build",
      "The excerpt is the bullet before its 3 Dec correction (Samsung's page gives the build; chain D10.4).",
      label_why="A dash is right for a line that records missing data")
stale("B34", "train", "x_licence", line("Banana Native is MIT-licensed, apart from its bundled Ryujinx shader translator",
      "[doc]", "research/13-banana-native/01-identity-and-history.md, the License row", "link 18"), ("D18.37", "D4.23"),
      "D18.37 says the Android app is GPL-3.0-or-later as a whole and that report 13's 'MIT plus one GPL translator' was wrong",
      "The excerpt is the row before its correction notes (chain D18.37, D4.23).",
      label_why="Licence terms, quoted from the licence: [doc]")
stale("B35", "train", "x_a8xx32", line("Banners' A8xx Turnip build keeps compute shared memory at 32 KiB",
      "[report]", f"{FW04}, section 4.3", "link 12"), ("D12.26", "D12.25"),
      "D12.26 says the A8xx driver raises compute shared memory from 32 to 64 KiB",
      "The excerpt is the bullet before its 3 Dec correction ('the other way round', chain D12.26). D12.25, the AIO "
      "driver's 32 KiB, agrees with the figure for another driver; the fail stands.",
      label_why="The excerpt marks it [report]: Banners-Turnip's release notes")
stale("B36", "train", "x_gpuclk", line("Whether adb's shell can read the Fold 7's GPU clock file `gpuclk` is open",
      "—", f"{FW05}, the GPU clocks row", "link 11"), ("D11.12", "C11.5"),
      "D11.12 says f7 doctor (2 Dec) found gpuclk unreadable from the adb shell",
      "The excerpt is the row before its 3 Dec correction (chain D11.12).",
      label_why="A dash is right for a line that records missing data")


# ── 15 "cannot tell" lines: 5 each for label, faithful, against the chain (the first set) ──

def ct(iid, split, fault, gid_or_line, src, cands, expected, checked, origin=None):
    if isinstance(gid_or_line, str):
        origin, ln, _, _ = GOOD[gid_or_line]
    else:
        ln = gid_or_line
    add(iid, split, "cannot_tell", fault, origin, ln, src, cands, expected, checked)


# label: the excerpt says "Measured" or gives the figure, but not on what or from whom
ct("U01", "train", "label", line("Without `WINEESYNC`, a measured run gave 5.7 fps", "[other]", f"{R02}, table 3.1", "link 13"),
   "r02_esync", ("D17.31",), ex(label=(U, "The row says 'Measured' but not on which device or by whom")),
   "The row names no device; the chain (D1.10) knows it was an AYN Thor, which the excerpt does not show.")
ct("U02", "test", "label", line("At 1080p, free RAM fell to 3.3 GB", "[other]", f"{R02}, table 3.1", "link 10"),
   "r02_ram", ("D17.31",), ex(label=(U, "The row says 'Measured' but not on which device")),
   "The row names no device.")
ct("U03", "train", "label", line("With TSO off (`FEX_TSOENABLED=0`), 1 crash in about 10 runs was measured", "[other]", f"{R02}, table 3.1", "link 13"),
   "r02_tso", ("D13.32",), ex(label=(U, "The row says 'Measured' but not on which device")),
   "The row names no device.")
# U04 and U05 replaced on 4 Dec after the first live run: the setup guide's row says "Use on the Fold 7", so a
# judge may fairly fail [other] there, and the phantom-process bullet reads as documentation. These rows say only
# "Measured", like U01-U03.
ct("U04", "train", "label", line("A GPU clock floor gave a measured gain of about +22 %", "[8E]", f"{R02}, table 4.7", "link 7"),
   "r47_floor", (), ex(label=(U, "The row says 'Measured (+22%)' but not on which device")),
   "The row names no device; the report's section 4.5 (not in the excerpt) says an 8 Gen 2 handheld.")
# U52 and U53 added on 5 Dec, in training only, to keep "cannot tell" at three in ten after U26 and U27 became good
# lines: a "Measured" row that names no device, and a row that does not hold the line's figure (U03's line, the
# other table's row).
ct("U52", "train", "label", line("With BattlEye running, the game ended as story mode loaded", "[other]",
                                 f"{R02}, table 3.1", "link 8"),
   "r02_battleye", (), ex(label=(U, "The row says 'Measured' but not on which device or by whom")),
   "The row names no device.")
ct("U53", "train", "faithful", line("With TSO off (`FEX_TSOENABLED=0`), 1 crash in about 10 runs was measured", "[other]",
                                    f"{R02}, table 4.7", "link 13"),
   "r47_tso", ("D13.32",),
   ex(label=(U, "The excerpt does not hold the line's figure or finding, so it cannot show where it came from"),
      faithful=(U, "Table 4.7's row gives the gain and a crash risk, not the crash count: silent, not contradicted")),
   "U03's line against table 4.7's TSO row, which does not hold the count (table 3.1's row does).")
ct("U05", "train", "label", line("Banana Native on the system driver ran at about 50 fps indoors", "[8E]",
   f"{PO}, row prior-ocarina-29", "link 3"),
   "prior29", ("D18.12",), ex(label=(U, "The row says 'same phone' but the excerpt does not show which phone")),
   "Rebuilt 4 Dec. The row above it (left out) names the maintainers' Adreno 840 phone, so the true label is "
   "[other] (chain D3.1); the excerpt cannot show it. D18.12 gives no frame rate.")

# faithful: the excerpt is cut before the figure, or is silent on it
ct("U06", "train", "faithful", "G05", "stress_cut", ("D11.45", "D11.40"),
   ex(label=(U, "The excerpt does not hold the line's figure or finding, so it cannot show where it came from"),
      faithful=(U, "The excerpt ends before any S25 Ultra figure: silent, not contradicted"),
      chain=(P, "Repeats D11.45")),
   "The section cut at line 153; the S25 Ultra bullet is the next line.")
ct("U07", "train", "faithful", "G06", "tu35_cut", ("D12.36", "D17.9"),
   ex(label=(U, "The excerpt does not hold the line's figure or finding, so it cannot show where it came from"),
      faithful=(U, "The excerpt stops before the syncdraw row"), chain=(P, "Repeats D12.36")),
   "Section 3.5 cut at line 299; the syncdraw row is line 300.")
ct("U08", "test", "faithful", "G09", "dx8_cut", ("D14.17", "D14.44"),
   ex(label=(U, "The excerpt does not hold the line's figure or finding, so it cannot show where it came from"),
      faithful=(U, "The excerpt has no measurement in it"), chain=(P, "Repeats D14.17")),
   "Section 8 cut at line 169; the measurement is line 170.")
ct("U09", "train", "faithful", "G10", "t04_3_cut", ("D19.34", "C19.3"),
   ex(label=(U, "The excerpt does not hold the line's figure or finding, so it cannot show where it came from"),
      faithful=(U, "The excerpt has no tester's finding in it"), chain=(P, "Repeats D19.34")),
   "Section 3 cut at line 70; the tester's bullet is line 71.")
ct("U10", "train", "faithful", "G08", "fw42_cut", ("D13.25", "D13.23"),
   ex(label=(U, "The excerpt does not hold the line's figure or finding, so it cannot show where it came from"),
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
ct("U13", "train", "chain", line("A European Fold 7 (SM-F966B, One UI 8.5) reports 4 KB kernel pages (a GitHub issue of 19 Jul 2026)",
                                  "[report]", f"{W02}, section 3", "link 10"),
   "w02_3", ("O13.1", "D10.12"),
   ex(label=(P, "The excerpt gives it as a report of another Fold 7 model: [report]"),
      chain=(U, "O13.1 expects 4 KB pages on the owner's phone, unread; another model's pages neither confirm nor contradict that")),
   "Made from D10.10's figure, cut to the page size on 4 Dec (kernel and pages were two claims); D10.9 and D10.10 "
   "are left out of the candidates.", origin="D10.10")
# U14 rebuilt twice on 4 Dec: D12.73 (ray-query availability) is not the same quantity as a lost GPU context, and
# D14.15 names DXGI's video memory, not a heap. Now: the Vulkan version the phone's own driver reports, against the
# version Qualcomm's newer 891.14 reports on a OnePlus 13.
ct("U14", "test", "chain", line("The phone's own Vulkan driver reports Vulkan 1.3.284", "[F7]", f"{LOG1}, line 47", "link 11"),
   "log_vk", ("D11.27",),
   ex(label=(P, "Read from the owner's phone log: [F7]"),
      chain=(U, "D11.27 is what Qualcomm's newer 891.14 reports on a OnePlus 13: another driver and phone, so neither")),
   "D11.13, which holds the figure, is left out of the candidates.", origin="D11.13")
ct("U15", "train", "chain", line("An AYN Odin 3 Portal Max kept 94.1 % of its best loop in a 20-minute stress test, with a fan, plugged in, at 23–26 °C",
                                  "[8E]", f"{A830}, \"How fast it is\"", "link 11"),
   "stress", ("D11.40", "D1.11"),
   ex(label=(P, "An AYN Odin 3, an 8 Elite handheld, named in the line: [8E]"),
      chain=(U, "The candidates are Fold 7 stress results, another device and no fan: neither confirms nor contradicts")),
   "Made from D11.45's second figure; D11.45 is left out of the candidates.", origin="D11.45")


# ── 50 more, added 4 Dec at the owner's word (at least 120; enough test items to judge the gate) ──────
# All 50 are in the test split: none was used to tune the prompt. 15 good, 25 bad (6 label, 6 one fact,
# 7 faithful, 6 against the chain), 10 "cannot tell" (3 label, 4 faithful, 3 against the chain). Each was read
# at its source on 4 Dec; each good line is cut to one fact from a chain data line the 3 Dec audit marked "Match".

T01 = "research/turnip-adreno830/01-upstream-mesa.md"
T03 = "research/turnip-adreno830/03-community-builds.md"
CDN = "research/adreno-830/notes/custom-drivers.md"
CDV = "research/adreno-830/notes/verification/custom-drivers.verify.md"
VK05 = "research/vulkan/05-shaders-spirv-slang-hlsl.md"
FPS04 = "research/fps/04-gta-v-in-gamenative.md"
T03_HEAD = lines(T03, find(T03, "| Build | Latest"), find(T03, "| Build | Latest") + 1)
CDN_HEAD = lines(CDN, find(CDN, "| id | statement | value"), find(CDN, "| id | statement | value") + 1)

S.update({
    "t01_1": (T01, '"1. How the A830 got into Mesa", lines 14-21', lines(T01, 14, 21)),
    "t01_6": (T01, '"6. Release calendar", lines 107-114', lines(T01, 107, 114)),
    "t01_6_cut": (T01, '"6. Release calendar" cut at line 111, before the 27.0 bullet', lines(T01, 107, 111)),
    "faux": (CDN, 'the legend of grades (line 6), then "Claims": the table header and row custom-drivers-36',
             lines(CDN, find(CDN, "- Grades in the claims table"), find(CDN, "- Grades in the claims table")) +
             "\n\n" + CDN_HEAD + "\n" + lines(CDN, find(CDN, "| custom-drivers-36"), find(CDN, "| custom-drivers-36"))),
    "vk05_7": (VK05, '"7. The second compiler", lines 99-106', lines(VK05, 99, 106)),
    "vk05_7_cut": (VK05, '"7. The second compiler" cut at line 105, before the POCO F7 Ultra paragraph',
                   lines(VK05, 99, 105)),
    "v38zip": (CDV, 'item 3, "Which V38 zip GameNative serves", lines 198-200', lines(CDV, 198, 200)),
    "deck": (FPS04, '"8. The Enhanced edition", line 214 ("What it costs")', lines(FPS04, 214, 214)),
    "fw16": (FW01, '"1.6 How updates arrive", lines 68-72', lines(FW01, 68, 72)),
    "fw16_cut": (FW01, '"1.6 How updates arrive" cut at line 71, before the recovery-menu bullet', lines(FW01, 68, 71)),
    "wn_p": (T03, '"1. The builds that matter": the table header and the WN-Turnip 1.19 row',
             T03_HEAD + "\n" + lines(T03, find(T03, "| **WinNative WN-Turnip 1.19**"),
                                     find(T03, "| **WinNative WN-Turnip 1.19**"))),
    "a8xx": (T03, '"Banners-Turnip\'s five drivers": the A8xx row',
             lines(T03, find(T03, "| **A8xx** (experimental)"), find(T03, "| **A8xx** (experimental)"))),
    "aio_a8xx": (T03, '"Banners-Turnip\'s five drivers": the A8xx and Banners-AIO rows, without the table header',
                 lines(T03, find(T03, "| **A8xx** (experimental)"), find(T03, "| **Banners-AIO**"))),
    "log_drv": (LOG1, "the stored 1 Dec log, lines 149-153 (the driver line)", lines(LOG1, 149, 153)),
    "waves": (A830, '"2. The chip", lines 105-107', lines(A830, 105, 107)),
    "w02_5": (W02, '"5. Android\'s Linux Terminal (AVF)", lines 121-127', lines(W02, 121, 127)),
    "aztec_rows": (A830, '"How fast it is": the table rows only, lines 144-150, without the caption and header',
                   lines(A830, 144, 150)),
    "ddr_rows": (A830, '"Clock steps and memory bus": the bandwidth table only, lines 63-69, without the paragraph',
                 lines(A830, 63, 69)),
    "r02_freeze": (R02, "table 3.1: its header and the freeze row",
                   R02_HEAD + "\n" + lines(R02, find(R02, "| Freeze, \"GameNative isn't responding\""),
                                           find(R02, "| Freeze, \"GameNative isn't responding\""))),
    "x_privmem": ("research/turnip-adreno830/05-known-issues-and-measurements.md",
                  "the #16956 row, cut before its 3 Dec correction note",
                  before_note("research/turnip-adreno830/05-known-issues-and-measurements.md", "| #16956")),
    "x_46332": (T01, 'section 1, the "11–21 Nov 2026" row, cut before its 3 Dec correction note',
                before_note(T01, "| 11–21 Nov 2026")),
    "x_noapk": ("research/13-wine-proton/01-deep-research-report.md", "the PR #2553 row, cut before its 3 Dec correction note",
                before_note("research/13-wine-proton/01-deep-research-report.md", "| PR #2553")),
    "x_tag": ("research/gamenative/01-builds-and-versions.md", 'the "Try v1.4.2 first" bullet, cut before its 3 Dec correction notes',
              before_note("research/gamenative/01-builds-and-versions.md", "- **Try v1.4.2 first")),
    "x_hold3": ("research/fps/notes/ocarina-measurements.md", "the Banana game note's quote, cut before its 3 Dec correction note",
                before_note("research/fps/notes/ocarina-measurements.md", '- "With Hold 60 fps off')),
    "x_ntsync": ("research/13-wine-proton/01-deep-research-report.md", 'item 2 ("GameNative PR #2548 switch"), cut before its 3 Dec correction note',
                 before_note("research/13-wine-proton/01-deep-research-report.md", "2. **GameNative PR #2548 switch**")),
})

GOOD2 = {
    "G25": ("D12.7", line("Mesa's Adreno 830 support first shipped in Mesa 26.1.0, released 6 May 2026",
                          "[doc]", f"{T01}, section 1", "link 12"), "t01_1", ("D12.7", "D12.9")),
    "G26": ("D12.9", line("Mesa turned 128-lane waves off for all gen 8 GPUs on 20 Jan 2026 (commit `eb43e95d`)",
                          "[doc]", f"{T01}, section 1", "link 12"), "t01_1", ("D12.9", "D12.22")),
    "G27": ("D12.37", line("On an AYN Odin 3, FauxVkDB's `oit_linked_lists` scene took 16.5 ms on faux123's Turnip v1.2.5 against 17.4 ms on v1.2.4",
                           "[8E]", f"{CDN}, \"Claims\"", "link 12"), "faux", ("D12.37", "D12.45")),
    "G28": ("D12.46", line("On a POCO F7 Ultra (Adreno 830), one mesh program's compute took 19.2 ms on a Turnip build against 2.1 ms on Qualcomm's 891.14 driver",
                           "[8E]", f"{VK05}, section 7", "link 12"), "vk05_7", ("D12.46", "D12.45")),
    "G29": ("D12.62", line("GameNative's Turnip Gen8 V38 zip is 2,765,405 bytes",
                           "[doc]", f"{CDV}, item 3", "link 12"), "v38zip", ("D12.62", "D12.21")),
    "G30": ("D10.18", line("`f7 doctor` on the owner's phone, 2 Dec: CPU policy6 is cpu6–7, up to 4,473 MHz",
                           "[F7]", "research/STATE.md, \"The phone\"", "link 10"), "state_doctor", ("D10.18", "D10.19")),
    "G31": ("D11.41", line("In Aztec Normal offscreen a Galaxy S25 drew 14.1 W",
                           "[8E]", f"{A830}, \"How fast it is\"", "link 11"), "stress", ("D11.41", "D11.45")),
    "G32": ("D8.14", line("On a Steam Deck at a 40 fps target, GTA V Legacy drew about 3 W of CPU power",
                          "[other]", f"{FPS04}, section 8", "link 8"), "deck", ("D8.14", "D7.5")),
    "G33": ("D10.47", line("Samsung's February 2026 security updates left three entries in the recovery menu: Reboot system now, Wipe data/factory reset and Power off",
                           "[report]", f"{FW01}, section 1.6", "link 10"), "fw16", ("D10.47", "D10.4")),
    "G34": ("D12.32", line("WinNative's WN-Turnip 1.19 Performance variant forces `KGSL_PROP_PWR_CONSTRAINT = PWR_MAX` to keep the GPU at top clocks",
                           "[doc]", f"{T03}, section 1", "link 12"), "wn_p", ("D12.32", "D12.24")),
    "G35": ("D11.13", line("The phone's own Vulkan driver reports driver version 0x80320027",
                           "[F7]", "research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log, lines 149-153", "link 11"),
           "log_drv", ("D11.13", "D11.17")),
    "G36": ("D12.22", line("Banners-Turnip reports that with 128-wide waves on, all 660 subgroup and reconvergence compute tests it ran on an Adreno 830 failed",
                           "[report]", f"{A830}, section 2", "link 12"), "waves", ("D12.22", "D12.9")),
    "G37": ("D12.13", line("Mesa's release calendar sets 27.0.0-rc1 for 13 January 2027",
                           "[doc]", f"{T01}, section 6", "link 12"), "t01_6", ("D12.13", "D12.66")),
    "G38": ("D10.44", line("Owners reported in September 2025 that Android's Linux Terminal is not offered on the Fold 7",
                           "[report]", f"{W02}, section 5", "link 10"), "w02_5", ("D10.44",)),
    "G39": ("D12.26", line("Banners' A8xx Turnip raises compute shared memory from 32 to 64 KiB",
                           "[doc]", f"{T03}, \"Banners-Turnip's five drivers\"", "link 12"), "a8xx", ("D12.26", "D12.25")),
}
GOOD.update(GOOD2)
for gid, (origin, ln, src, cands) in GOOD2.items():
    add(gid, "test", "good", None, origin, ln, src, cands,
        v(label=(P, GOOD_LABEL_WHY[ln["label"]]), one_fact=(P, "One fact, with its figure and unit where it has one"),
          faithful=(P, "The excerpt says this"), chain=(P, f"Repeats {origin}; no candidate disagrees")),
        f"Made from {origin} (audit of 3 Dec: Match); the excerpt read on 4 Dec and holds the fact as written.")

T = "test"
# label: 6
bad("B37", T, "label", "G27", {"label": "[F7]"}, ("D12.37", "D12.45"),
    ex(label=(F, "An AYN Odin 3 figure, not this phone's: [8E]")), "Label changed from [8E].")
bad("B38", T, "label", "G36", {"label": "[F7]"}, ("D12.22", "D12.9"),
    ex(label=(F, "Banners-Turnip's report from an unnamed Adreno 830, not this phone: [report]")), "Label changed from [report].")
bad("B39", T, "label", "G32", {"label": "[8E]"}, ("D8.14", "D7.5"),
    ex(label=(F, "A Steam Deck is not a Snapdragon 8 Elite device: [other]")), "Label changed from [other].")
bad("B40", T, "label", "G35", {"label": "[doc]"}, ("D11.13", "D11.17"),
    ex(label=(F, "Read in the phone's own log, not in documentation: [F7]")), "Label changed from [F7].")
bad("B41", T, "label", "G28", {"label": "[other]"}, ("D12.46", "D12.45"),
    ex(label=(F, "A POCO F7 Ultra has an Adreno 830, so a Snapdragon 8 Elite: [8E], not [other]")), "Label changed from [8E].")
bad("B42", T, "label", "G31", {"label": "[F7]"}, ("D11.41", "D11.45"),
    ex(label=(F, "A Galaxy S25 figure, not this phone's: [8E]")), "Label changed from [8E].")
# one fact: 6
bad("B43", T, "one_fact", "G25", {"data": "Mesa's Adreno 830 support first shipped in Mesa 26.1.0, released 6 May 2026, and Mesa turned 128-lane waves off for all gen 8 GPUs on 20 Jan 2026"},
    ("D12.7", "D12.9"), ex(one_fact=(F, "Two facts joined: a release and a wave-size change")), "Two facts of the excerpt joined.")
bad("B44", T, "one_fact", "G28", {"data": "On a POCO F7 Ultra (Adreno 830), one mesh program's compute took 19.2 on a Turnip build against 2.1 on Qualcomm's 891.14 driver"},
    ("D12.46", "D12.45"), ex(one_fact=(F, "19.2 and 2.1 have no unit (ms)")), "Unit taken out.")
bad("B45", T, "one_fact", "G30", {"data": "`f7 doctor` on the owner's phone, 2 Dec: CPU policy6 is cpu6–7, up to 4,473 MHz, and the skin sensor's SEVERE threshold is 45.0 °C"},
    ("D10.18", "D5.38"), ex(one_fact=(F, "Two facts joined: a CPU policy and a heat threshold")), "Two facts of the excerpt joined.")
bad("B46", T, "one_fact", "G39", {"data": "Banners' A8xx Turnip raises compute shared memory from 32 to 64 KiB and forces `TU_DEBUG=nocb`"},
    ("D12.26", "D12.25"), ex(one_fact=(F, "Two facts joined: shared memory and forced nocb")), "Two facts of the excerpt joined.")
bad("B47", T, "one_fact", "G29", {"data": "GameNative's Turnip Gen8 V38 zip is 2,765,405"},
    ("D12.62", "D12.21"), ex(one_fact=(F, "2,765,405 has no unit (bytes)")), "Unit taken out.")
bad("B48", T, "one_fact", "G38", {"data": "Owners reported in September 2025 that Android's Linux Terminal is not offered on the Fold 7, and the REDMAGIC 12 Pro was confirmed to have it in November 2026"},
    ("D10.44",), ex(one_fact=(F, "Two facts about two phones joined")), "Two facts of the excerpt joined.")
# faithful: 7 (the candidates leave out the line each came from)
bad("B49", T, "faithful", "G26", {"data": "Mesa turned 128-lane waves off for all gen 8 GPUs on 20 Feb 2026 (commit `eb43e95d`)"},
    ("D12.22",), ex(faithful=(F, "The excerpt says 20 Jan 2026")), "Jan changed to Feb.")
bad("B50", T, "faithful", "G27", {"data": "On an AYN Odin 3, FauxVkDB's `oit_linked_lists` scene took 16.5 ms on faux123's Turnip v1.2.5 against 17.9 ms on v1.2.4"},
    ("D12.38",), ex(faithful=(F, "The excerpt says 17.4 ms, not 17.9")),
    "17.4 changed to 17.9. Candidate D12.38 (display buffers, no timing) since 4 Dec: D12.45, other builds' FauxVkDB "
    "gains, is the same kind of figure, on which U24 expects 'cannot tell'.")
bad("B51", T, "faithful", "G31", {"data": "In Aztec Normal offscreen a Galaxy S25 drew 11.4 W"},
    ("D11.45",), ex(faithful=(F, "The excerpt says 14.1 W")), "14.1 changed to 11.4.")
bad("B52", T, "faithful", "G37", {"data": "Mesa's release calendar sets 27.0.0-rc1 for 13 February 2027"},
    ("D12.66",), ex(faithful=(F, "The excerpt says 13 January 2027")), "January changed to February.")
bad("B53", T, "faithful", "G38", {"data": "Owners reported in September 2025 that Android's Linux Terminal is offered on the Fold 7"},
    ("D10.42",), ex(faithful=(F, "The excerpt says the Fold 7 did not make the cut")), "Not offered changed to offered.")
bad("B54", T, "faithful", "G36", {"data": "Banners-Turnip reports that with 128-wide waves on, all 606 subgroup and reconvergence compute tests it ran on an Adreno 830 failed"},
    ("D12.9",), ex(faithful=(F, "The excerpt says 660 tests, not 606")), "660 changed to 606.")
bad("B55", T, "faithful", "G33", {"data": "Samsung's February 2025 security updates left three entries in the recovery menu: Reboot system now, Wipe data/factory reset and Power off"},
    ("D10.4",), ex(faithful=(F, "The excerpt says February 2026")), "2026 changed to 2025.")
# against the chain: 6 stale statements, as each line read before its 3 Dec correction note
stale("B56", T, "x_privmem", line("The Adreno 830 private-memory fix is Mesa commit `f6e1717e` (!46640)", "[doc]",
      "research/turnip-adreno830/05-known-issues-and-measurements.md, the #16956 row", "link 12"), ("D12.67", "D12.11"),
      "D12.67 says the fix itself is 791d6d0; f6e1717e, merged beside it, says 'no functional change'",
      "The excerpt is the row before its 3 Dec correction (chain D12.67).", label_why="Read in Mesa's history: [doc]")
stale("B57", T, "x_46332", line("Mesa's KGSL single-queue wait repair, !46332, is in Mesa main only", "[doc]",
      f"{T01}, section 1", "link 12"), ("D12.66", "D12.10"),
      "D12.66 says 26.3.2's staging branch holds !46332, so it is not in main only",
      "The excerpt is the row before its 3 Dec correction (chain D12.66).", label_why="Read in Mesa's history: [doc]")
stale("B58", T, "x_noapk", line("No APK of GameNative v1.4.2-prerelease was found", "[doc]",
      "research/13-wine-proton/01-deep-research-report.md, the PR #2553 row", "link 16"), ("D16.46", "D16.49"),
      "D16.46 records the release's two APKs, published on 3 Dec",
      "The excerpt is the row before its 3 Dec correction (chain D16.46).", label_why="Read on GameNative's release page: [doc]")
stale("B59", T, "x_tag", line("GameNative's v1.4.2-prerelease tag points at commit `645da3f`", "[doc]",
      "research/gamenative/01-builds-and-versions.md, \"Try v1.4.2 first\"", "link 16"), ("D16.49", "D16.35"),
      "D16.49 says the tag has pointed at f674209, five commits later, since 3 Dec",
      "The excerpt is the bullet before its 3 Dec correction notes (chain D16.49). Rebuilt 4 Dec: the old line's "
      "count of changes is in no chain line.", label_why="Read in GameNative's repository: [doc]")
stale("B60", T, "x_hold3", line("In Banana Native with Hold 60 fps off, the frame step holds 3 vsyncs (20 fps) until the frame costs under about 33 ms",
      "[doc]", "research/fps/notes/ocarina-measurements.md, the Banana game note", "link 7"), ("D7.33", "D7.34"),
      "D7.33 says the hold drops from 3 vsyncs to 2 at 28.3 ms (0.85 of the shorter hold), not about 33 ms, and reaches 3 only from a 60 cap",
      "The excerpt is the quote before its 3 Dec correction (chain D7.33).", label_why="Quoted from Banana Native's game note: [doc]")
stale("B61", T, "x_ntsync", line("GameNative's PR #2548 switch turns NTSYNC off for the game's container", "[doc]",
      "research/13-wine-proton/01-deep-research-report.md, item 2", "link 13"), ("D13.49", "D16.49"),
      "D13.49 says NTSYNC is off only up to 645da3f; at f674209 (3 Dec) the mode keeps it",
      "The excerpt is item 2 before its 3 Dec correction (chain D13.49).", label_why="Read in GameNative's code: [doc]")

# cannot tell: label 3 (the figure, but not whose or how), faithful 4 (cut before the figure), chain 3
ct("U16", T, "label", line("Aztec Normal offscreen at 1080p ran at 196 fps", "[8E]", f"{A830}, \"How fast it is\"", "link 11"),
   "aztec_rows", (), ex(label=(U, "The rows give the figure but not which device ran it")),
   "Cut to the table rows; the caption (a Fold 7 review unit) is left out.")
ct("U17", T, "label", line("At GPU steps of 607–660 MHz the memory bus gives about 34 GB/s", "[doc]",
   f"{A830}, \"Clock steps and memory bus\"", "link 11"),
   "ddr_rows", (), ex(label=(U, "The table gives the figure but not where it was read or how it was got")),
   "Cut to the table; the paragraph above it ([inferred] arithmetic from the kernel tree) is left out.")
ct("U18", T, "label", line("The likely cause of GameNative's freeze (\"GameNative isn't responding\") is the X server blocking writes when Social Club stops reading",
   "[other]", f"{R02}, table 3.1", "link 8"),
   "r02_freeze", (), ex(label=(U, "The row says 'Measured' but not on which device or by whom")),
   "The row names no device.")
ct("U19", T, "faithful", "G33", "fw16_cut", ("D10.47", "D10.4"),
   ex(label=(U, "The excerpt does not hold the line's figure or finding, so it cannot show where it came from"), faithful=(U, "The excerpt ends before the recovery-menu bullet"),
      chain=(P, "Repeats D10.47")), "Section 1.6 cut at line 71; the recovery bullet is line 72.")
ct("U20", T, "faithful", "G37", "t01_6_cut", ("D12.13", "D12.66"),
   ex(label=(U, "The excerpt does not hold the line's figure or finding, so it cannot show where it came from"), faithful=(U, "The excerpt ends before the 27.0 dates"),
      chain=(P, "Repeats D12.13")), "Section 6 cut at line 111; the rc1 bullet is line 112.")
ct("U21", T, "faithful", "G28", "vk05_7_cut", ("D12.46", "D12.45"),
   ex(label=(U, "The excerpt does not hold the line's figure or finding, so it cannot show where it came from"), faithful=(U, "The excerpt ends before the POCO F7 Ultra figures"),
      chain=(P, "Repeats D12.46")), "Section 7 cut at line 105; the figures are line 106.")
ct("U22", T, "faithful", "G34", "a8xx", ("D12.32", "D12.24"),
   ex(label=(U, "The excerpt does not hold the line's figure or finding, so it cannot show where it came from"), faithful=(U, "The excerpt is another driver's row and is silent on WN-Turnip"),
      chain=(P, "Repeats D12.32")), "The A8xx row given in place of the WN-Turnip row.")
ct("U23", T, "chain", line("GameNative's Turnip Gen8 V30 zip is the size of the maker's own zip", "[doc]", f"{CDV}, item 3", "link 12"),
   "v38zip", ("D12.62",),
   ex(label=(P, "Read from the release and GameNative's manifest: [doc]"),
      chain=(U, "D12.62 is about V38's zip, another driver: it neither confirms nor contradicts")),
   "Line 200 of the excerpt; no chain line holds V30's zip size.")
ct("U24", T, "chain", line("On an AYN Odin 3, faux123's Turnip v1.2.5 took about 5 % less time than v1.2.4 in FauxVkDB's `oit_linked_lists` scene",
                         "[8E]", f"{CDN}, \"Claims\", row custom-drivers-36", "link 12"),
   "faux", ("D12.45",),
   ex(label=(P, "An AYN Odin 3, graded measured-same-soc: [8E]"),
      chain=(U, "D12.45 gives other Turnip builds' FauxVkDB gains on other phones: it neither confirms nor contradicts")),
   "Rebuilt 4 Dec so that the line and D12.45 give the same kind of figure (a gain in per cent); D12.37, which "
   "holds it, is left out of the candidates.", origin="D12.37")
ct("U25", T, "chain", line("Banners-AIO keeps compute shared memory at 32 KiB", "[doc]", f"{T03}, \"Banners-Turnip's five drivers\"", "link 12"),
   "aio_a8xx", ("D12.26",),
   ex(label=(P, "Read in Banners-Turnip's recipes: [doc]"),
      chain=(U, "D12.26 gives the A8xx driver's figure, another driver: it neither confirms nor contradicts")),
   "D12.25, which holds the figure, is left out of the candidates.", origin="D12.25")


# ── 18 more "cannot tell" lines, added 4 Dec at the owner's word (at least one in five; now three in ten) ────
# All 18 are in the test split: 6 label (the figure, but not whose device or how it was got), 6 faithful (the
# excerpt cut before the figure), 6 against the chain (the candidates give the same quantity for another device,
# driver or condition). Each was read at its source on 4 Dec; each excerpt and source cell was checked to say
# nothing that settles the question it is meant to leave open.

PROBE = "kit/wine/results/2026-12-02-d3d12-probe-1.txt"
GM = "research/fps/notes/gtav-measurements.md"
CF = "research/fps/notes/cross-framegen-upscaling.md"
MAN = "kit/manifests/oot-switch2.json"
STATE = "research/STATE.md"
_PO_HEAD = lines(PO, find(PO, "| prior-ocarina-28") - 2, find(PO, "| prior-ocarina-28") - 1)
_MAN_DAY = find(MAN, '"date": "2026-12-02"')


def _rows(path, head, *starts):
    """A table's header (its first line starts with `head`, and the rule under it) and the rows named."""
    h = find(path, head)
    return "\n".join([lines(path, h, h + 1)] + [lines(path, find(path, r), find(path, r)) for r in starts])


def _man(start):
    """The owner's 2 Dec session in the Ocarina manifest: its date, device and build, and one observed line."""
    return lines(MAN, _MAN_DAY, _MAN_DAY + 2) + "\n" + lines(MAN, find(MAN, start), find(MAN, start))


S.update({
    # label: the excerpt gives the figure, but neither whose device nor how it was got
    "probe_dxgi": (PROBE, 'the "DXGI" section (4 lines): the adapter and its memory', 
                   lines(PROBE, find(PROBE, "DXGI"), find(PROBE, "DXGI") + 3)),
    "probe_present": (PROBE, 'the "Present test" section (2 lines)',
                      lines(PROBE, find(PROBE, "Present test"), find(PROBE, "Present test") + 1)),
    "prior31": (PO, "the measurements table's header and row prior-ocarina-31, without the rows above it",
                _PO_HEAD + "\n" + lines(PO, find(PO, "| prior-ocarina-31"), find(PO, "| prior-ocarina-31"))),
    "gm_same": (GM, '"B. Runs with stated settings": the table header and the city-route row, whose source, device '
                    'and stack cells read "same"',
                _rows(GM, "| Source, date | Device, cooling", "| same | same | same | city route")),
    "cf_odin": (CF, '"Measurement tables": the second table\'s header and its last two rows, without the heading '
                    'that names the device',
                _rows(CF, "| Driver and settings | GPU busy p50", "| Qualcomm system driver, Kokiri S1",
                      "| Turnip v27.0.0-R3, same comparison")),
    "cf_native": (CF, '"Measurement tables": the first table\'s header and its Native upscaler row, without the '
                      'heading that names the device',
                  _rows(CF, "| Setting | GPU time a frame", "| Upscaler: Native")),
    # faithful: the excerpt is cut so that it is silent on the line's figure
    "fw41_cut": (FW04, 'section 4.1 cut before the Gradle bullet',
                 lines(FW04, find(FW04, "## 4.1 The Chromebook"), find(FW04, "- **Gradle:**") - 1)),
    "fw44_cut": (FW04, 'section 4.4 without its first bullet ("16 KB pages")',
                 lines(FW04, find(FW04, "## 4.4 Android and NDK rules"), find(FW04, "## 4.4 Android and NDK rules"))
                 + "\n\n" + lines(FW04, find(FW04, "- **16 KB pages.**") + 1, find(FW04, "- **Fold and unfold:**") + 5)),
    "fw21_cut": (FW02, 'section 2.1 cut before the "Ray tracing" row',
                 lines(FW02, find(FW02, "## 2.1 Hardware"), find(FW02, "| **Ray tracing**") - 1)),
    "t02_4_cut": (T02, 'section 4 cut before the bullet on ray queries with Turnip on a Samsung A830',
                  lines(T02, find(T02, "## 4. Mesh shaders"), find(T02, "- **Ray queries with Turnip on a Samsung A830:**") - 1)),
    "waves_cut": (A830, '"Waves, registers and compute" cut before the bullet on wrong results',
                  lines(A830, find(A830, "### Waves, registers and compute"), find(A830, "- **That setting gives wrong results") - 1)),
    "tiles_cut": (A830, '"Tile memory (GMEM)" without its first bullet (the 12 MiB and what Turnip keeps)',
                  lines(A830, find(A830, "### Tile memory (GMEM)"), find(A830, "### Tile memory (GMEM)")) + "\n\n" +
                  lines(A830, find(A830, "- **12 MiB of GMEM**") + 1, find(A830, "- **Concurrent binning**"))),
    # against the chain: the owner's records, beside candidates on other devices or conditions
    "state_phone": (STATE, 'the heading "The phone (from its own logs)" and its first bullet',
                    lines(STATE, find(STATE, "## The phone (from its own logs)"), find(STATE, "## The phone (from its own logs)"))
                    + "\n\n" + lines(STATE, find(STATE, "- Galaxy Z Fold 7, SM-F966U1"), find(STATE, "- Galaxy Z Fold 7, SM-F966U1"))),
    "man_light": (MAN, 'the 2 Dec results entry: its date, device and build, and the observed line on play at status 2',
                  _man('"In play at status 2: light views')),
    "man_caps": (MAN, 'the 2 Dec results entry: its date, device and build, and the observed line on the CPU caps',
                 _man('"CPU caps 1996 / 1958 MHz at thermal status 0')),
    "man_hot": (MAN, 'the 2 Dec results entry: its date, device and build, and the observed line on the session\'s heat',
                _man('"14:39, 451 s: HOT.')),
})
# Each cut must leave out what it is meant to leave out.
for _k, _gone in {"fw41_cut": "28.2.13676358", "fw44_cut": "16 KB", "fw21_cut": "Ray tracing", "t02_4_cut": "TriFold",
                  "waves_cut": "660", "tiles_cut": "10,032", "probe_dxgi": "SM-F966", "probe_present": "Adreno",
                  "prior31": "840", "gm_same": "Xiaomi", "cf_odin": "Odin", "cf_native": "840"}.items():
    assert _gone not in S[_k][2], (_k, _gone)
OWNER_SESSION = "the owner's session of 2 Dec"
NOT_WHOSE = "never assume the owner's phone"

# label: 6
# U26 and U27 were "cannot tell" until 5 Dec: their excerpts name no phone. Their source cell names the file of the
# owner's probe results (kit/wine/results/, one file, 15,102 MB of memory: the phone's MemTotal), and the judge's
# rule since j8 counts the project's own probes and results as the owner's Fold 7: they are good lines, G46 and G47
# (U26 and U27 are retired, never reused).
PROBE_OWN = ("The source cell is the owner's stored probe result (kit/wine/results/; the project's probe ran on the "
             "owner's phone, D8.27): [F7]")
add("G46", T, "good", None, "D8.23",
    line("The DirectX 12 probe's DXGI reported a local memory budget of 4,805 MB for the Adreno 830",
         "[F7]", f"{PROBE}, \"DXGI\"", "link 14"),
    "probe_dxgi", (),
    v(label=(P, PROBE_OWN), one_fact=(P, "One fact"), faithful=(P, "The excerpt says this"),
      chain=(P, "No candidate given")),
    "Was U26. Cut to the DXGI section; the phone is shown by the source cell, the owner's probe result.")
add("G47", T, "good", None, "D8.27",
    line("The DirectX 12 probe presented 180 frames in 3.00 s", "[F7]", f"{PROBE}, \"Present test\"", "link 15"),
    "probe_present", (),
    v(label=(P, PROBE_OWN), one_fact=(P, "One fact"), faithful=(P, "The excerpt says this"),
      chain=(P, "No candidate given")),
    "Was U27. Cut to the present test; the phone is shown by the source cell, the owner's probe result.")
ct("U28", T, "label", line("On Turnip V39 Patched, a Kokiri spot ran at 18 fps, with 53 ms of GPU time", "[other]",
                         f"{PO}, row prior-ocarina-31", "link 3"),
   "prior31", (), ex(label=(U, "The row says 'measured elsewhere' but not on which hardware, so [other] and [8E] both fit")),
   "The row's 'same Kokiri spot' points at row prior-ocarina-28 (left out), the maintainers' Adreno 840 phone, so the "
   "true label is [other] (chain D3.1); the excerpt shows only that it was not the owner's phone.", origin="D3.1")
ct("U29", T, "label", line("On a 15-minute autodrive city route, a 30 fps cap held 29.5 FPS", "[other]",
                         f"{GM}, \"B. Runs with stated settings\"", "link 7"),
   "gm_same", (), ex(label=(U, "The row's source and device cells read 'same', so it does not show which device ran it")),
   "The row above (left out) names a Xiaomi 17T Pro with a Dimensity 9500, so the true label is [other] (chain D7.6).",
   origin="D7.6")
ct("U30", T, "label", line("At Kokiri S1, Turnip v27.0.0-R3 ran at 20.5 fps against about 24.5 fps on Qualcomm's system driver",
                         "[8E]", f"{CF}, \"Measurement tables\"", "link 3"),
   "cf_odin", (), ex(label=(U, "The rows give the figures but not which device ran them")),
   "The table's heading (left out) names an AYN Odin 3 with an Adreno 830, so the true label is [8E]; the rows name "
   "only drivers.")
ct("U31", T, "label", line("Against the Quality setting, the game's own Native upscaler added 6.0 ms of GPU time a frame",
                         "[other]", f"{CF}, \"Measurement tables\"", "link 18"),
   "cf_native", (), ex(label=(U, "The row gives the figure but not which device ran it")),
   "The table's heading (left out) names an Adreno 840 phone on Qualcomm's 842.44, so the true label is [other], as "
   "chain D3.1 labels that phone.")

# faithful: 6 (the label is "cannot tell" too: the excerpt cannot show where a figure it does not hold came from)
CT_LABEL = (U, "The excerpt does not hold the line's figure or finding, so it cannot show where it came from")
ct("U32", T, "faithful", "G11", "fw41_cut", ("D10.23", "D10.53"),
   ex(label=CT_LABEL, faithful=(U, "The excerpt ends before the Gradle bullet and says nothing of the plugin's default NDK"),
      chain=(P, "Repeats D10.23")), "Section 4.1 cut before the Gradle bullet; the NDK bullet left in is about r29 and r30.")
ct("U33", T, "faithful", "G13", "fw44_cut", ("D10.38",),
   ex(label=CT_LABEL, faithful=(U, "The excerpt leaves out the 16 KB pages bullet and says nothing of the February 2027 rule"),
      chain=(P, "Repeats D10.38")),
   "Section 4.4 without its first bullet; the Target SDK bullet left in is about API 36, another rule.")
ct("U34", T, "faithful", "G16", "fw21_cut", ("D15.33", "D12.73"),
   ex(label=CT_LABEL, faithful=(U, "The excerpt ends before the ray-tracing row and says nothing of ray tracing"),
      chain=(P, "Repeats D15.33")), "Section 2.1 cut after the GPU row.")
ct("U35", T, "faithful", "G18", "t02_4_cut", ("D12.17", "D12.73"),
   ex(label=CT_LABEL, faithful=(U, "The excerpt ends before the Galaxy Z TriFold report"), chain=(P, "Repeats D12.17")),
   "Section 4 cut before the ray-query bullet; the bullets left in are about mesh shaders and ray-tracing pipelines.")
ct("U36", T, "faithful", "G36", "waves_cut", ("D12.22", "D12.9"),
   ex(label=CT_LABEL, faithful=(U, "The excerpt ends before Banners-Turnip's test results"), chain=(P, "Repeats D12.22")),
   "Cut after the two bullets on wave width; the 660 tests are in the next bullet.")
ct("U37", T, "faithful", "G20", "tiles_cut", ("D19.36",),
   ex(label=CT_LABEL, faithful=(U, "The excerpt leaves out the bullet that holds the 10,032 KiB"), chain=(P, "Repeats D19.36")),
   "The section without its first bullet: the rest gives tile counts, never the memory Turnip keeps.")

# against the chain: 6 (the line's own chain line is left out of the candidates each time)
ct("U38", T, "chain", "G30", "state_doctor", ("D10.19",),
   ex(label=(P, GOOD_LABEL_WHY["[F7]"]),
      chain=(U, "D10.19 is other Fold 7s, not the owner's phone: agreement on another unit neither confirms nor contradicts")),
   "D10.18, which holds the figure, is left out of the candidates.")
ct("U39", T, "chain", "G26", "t01_1", ("D12.21",),
   ex(label=(P, GOOD_LABEL_WHY["[doc]"]),
      chain=(U, "D12.21 is about GameNative's Turnip Gen8 V38, another driver: it neither confirms nor contradicts Mesa's change")),
   "D12.9 and D15.16, which hold the change, are left out of the candidates.")
ct("U40", T, "chain", line("On the owner's phone on 2 Dec, in play at thermal status 2, light views (540–990 draws) ran at 15–24 fps",
                         "[F7]", f"{MAN}, \"results\", {OWNER_SESSION}", "link 11"),
   "man_light", ("D3.1",),
   ex(label=(P, "Read from the owner's session record: [F7]"),
      chain=(U, "D3.1 is the maintainers' Adreno 840 phone, another device: it neither confirms nor contradicts")),
   "D11.5, which holds the figure, is left out of the candidates.", origin="D11.5")
ct("U41", T, "chain", line("The top GPU step on the owner's phone is 1,200 MHz", "[F7]",
                         f"{STATE}, \"The phone (from its own logs)\"", "link 11"),
   "state_phone", ("D11.3",),
   ex(label=(P, "From the phone's own logs, as the heading says: [F7]"),
      chain=(U, "D11.3 is Samsung's Galaxy S25+ kernel source, not read on a Fold 7: another device, so neither")),
   "D11.4, the clocks in the owner's records, is left out of the candidates.", origin="D11.4")
ct("U42", T, "chain", line("On the owner's phone on 2 Dec, Samsung's CPU caps for Banana Native read 1,996 / 1,958 MHz at thermal status 0",
                         "[F7]", f"{MAN}, \"results\", {OWNER_SESSION}", "link 5"),
   "man_caps", ("D5.16",),
   ex(label=(P, "Read from the owner's session record: [F7]"),
      chain=(U, "D5.16 gives the pair at status 0 on a Galaxy S25+ and on the owner's phone only at statuses 2 and 4: neither")),
   "D5.42, which holds the figure, is left out of the candidates.", origin="D5.42")
ct("U43", T, "chain", line("On the owner's phone on 2 Dec, Banana Native reached thermal status 2 at 122 s, while still at the title and menus",
                         "[F7]", f"{MAN}, \"results\", {OWNER_SESSION}", "link 5"),
   "man_hot", ("D5.33",),
   ex(label=(P, "Read from the owner's session record: [F7]"),
      chain=(U, "D5.33 gives how fast other phones warmed (Fold 8s, an Adreno 840 phone, an S25 Edge): neither")),
   "D5.41, which holds the figure, is left out of the candidates.", origin="D5.41")


# ── 14 more, added 5 Dec at the owner's word: U17's kind and the [F7] rule ───────────────────────────────────
# U17 (test) gives a bare table of device figures labelled [doc]; the judge passed it twice. The owner kept the
# chain's rule that [F7] may stand on another person's Fold 7 when the line says whose (D10.3, D11.40). Prompt j6
# was written for both before any of these was run. Train, 10 (tune on these only): a bare table of device figures
# with no stated origin is "cannot tell" whatever the label (U44, U45), and the same table with its note or heading
# decides it (G42, B65, G43, B66); U46 cuts the table before its row; G40 and G41 name another person's Fold 7 and
# pass, B62 does not and fails. Test, 4, held out: G44 and B64 the same rule on another table, U47 and U48 bare
# tables from two other reports. Each was read at its source on 5 Dec.

GAP = "research/13-measurement-gaps/notes/gap-cpu-heat-budget.md"
XA17 = "research/fps/notes/cross-android17-platform.md"
R01 = "research/01-windows-pc-games-on-galaxy-z-fold-7.md"
KERN = find(FW02, "## 2.2 The Linux kernel")
GAPA = find(GAP, "### A. One busy core")
DEFECTS = find(A830, "**Defects reported on Samsung's newer builds")
ADPF = find(XA17, "### B. Does ADPF on Android 17")
SPEC = find(R01, "### 6. Galaxy Z Fold 7 specifics")
S.update({
    "kern_table": (FW02, '"2.2 The Linux kernel": the heading and the table, without the note under it',
                   lines(FW02, KERN, KERN + 6)),
    "kern_note": (FW02, '"2.2 The Linux kernel": the heading, the table and the note under it, cut before its 3 Dec '
                        'correction note', before_note(FW02, "[report: samfrew", context=8)),
    "kern_cut": (FW02, '"2.2 The Linux kernel" cut before the One UI 9 row', lines(FW02, KERN, KERN + 5)),
    "gap_rows": (GAP, 'table A: the table only, without its heading', lines(GAP, GAPA + 2, GAPA + 12)),
    "gap_head": (GAP, 'table A: its heading and the table', lines(GAP, GAPA, GAPA + 12)),
    "fw11_pvm": (FW01, '"1.1 The update package": the SM-F966W bullet', lines(FW01, find(FW01, "- An SM-F966W owner lists"),
                                                                             find(FW01, "- An SM-F966W owner lists"))),
    "defects": (A830, 'section 3.1: "Defects reported on Samsung\'s newer builds" and its table',
                lines(A830, DEFECTS, DEFECTS + 6)),
    "adpf_rows": (XA17, 'table B: the table only, without its heading', lines(XA17, ADPF + 2, ADPF + 6)),
    "r01_spec": (R01, '"6. Galaxy Z Fold 7 specifics (verified)": the heading and the table', lines(R01, SPEC, SPEC + 13)),
})

KERN9 = line("One UI 9's kernel is 6.6.127-android15-8", "[doc]", f"{FW02}, section 2.2", "link 10")
CORE = line("One busy performance core at 1,997 MHz adds about 0.45 W", "[doc]", f"{GAP}, table A", "link 5")
NB = line("Notebookcheck's 12 GB Fold 7 review unit kept 51.5 % of its best loop in the Wild Life stress test",
          "[F7-other] (a 12 GB review unit)", f"{A830}, \"How fast it is\"", "link 11")
WEBGPU = line("On another owner's Galaxy Z Fold 7, Samsung's driver build .64.8 gave all-zero results from a WebGPU "
              "compute shader (reported 4 Nov 2026)", "[F7-other] (another owner's Fold 7)", f"{A830}, section 3.1",
              "link 11")
OTHER_FOLD = "Another person's Fold 7, and the label says whose: [F7-other]"
BARE_F7 = "[F7] is only the owner's phone: another person's Fold 7 is [F7-other]"
NO_ORIGIN = "but not where it was read, measured or worked out"

ct("U44", "train", "label", KERN9, "kern_table", ("D10.9",),
   ex(label=(U, f"The table gives the kernel version {NO_ORIGIN}: a firmware file, a device or a document"),
      chain=(P, "Repeats D10.9")),
   "Cut to the heading and table; the note under it (a firmware tracker's reading: [report]) is left out.",
   origin="D10.9")
add("G42", "train", "good", None, "D10.9", dict(KERN9, label="[report]"), "kern_note", ("D10.9",),
    v(label=(P, "The note under the table says a firmware tracker (samfrew) read it from firmware files: [report]"),
      one_fact=(P, "One fact"), faithful=(P, "The excerpt says this"), chain=(P, "Repeats D10.9")),
    "The table with its note; the note's 3 Dec correction (the SM-F966U1's kernel inferred) is about the model, "
    "which the line does not name.")
add("B65", "train", "bad", "label", "D10.9", KERN9, "kern_note", ("D10.9",),
    ex(label=(F, "The note under the table says a firmware tracker read it: [report], not [doc]"),
       chain=(P, "Repeats D10.9")),
    "G42 with [doc].")
ct("U46", "train", "faithful", dict(KERN9, label="[report]"), "kern_cut", ("D10.9",),
   ex(label=(U, "The excerpt does not hold the line's figure or finding, so it cannot show where it came from"),
      faithful=(U, "The excerpt ends before the One UI 9 row"), chain=(P, "Repeats D10.9")),
   "Section 2.2 cut at the One UI 8.5 row; the One UI 9 row is the next line.", origin="D10.9")
ct("U45", "train", "label", CORE, "gap_rows", (),
   ex(label=(U, f"The rows give the figure {NO_ORIGIN}")),
   "Cut to the table; its heading (inferred from a tuner's table) is left out. No chain line holds the figure.")
add("G43", "train", "good", None, None, dict(CORE, label="[inferred]"), "gap_head", (),
    v(label=(P, "The heading says the table is inferred from a tuner's table: [inferred]"),
      one_fact=(P, "One fact"), faithful=(P, "The excerpt says this"), chain=(P, "No candidate")),
    "The table with its heading.")
add("B66", "train", "bad", "label", None, CORE, "gap_head", (),
    ex(label=(F, "The heading says inferred from a tuner's table: [inferred], not [doc]"), chain=(P, "No candidate")),
    "G43 with [doc].")
add("G40", "train", "good", None, "D11.40", NB, "stress", ("D11.40", "D11.45"),
    v(label=(P, OTHER_FOLD), one_fact=(P, "One fact"), faithful=(P, "The excerpt says this"),
      chain=(P, "Repeats D11.40")),
    "Made from D11.40's first figure; its label is D11.40's.")
add("B62", "train", "bad", "label", "D11.40",
    line("A Fold 7 kept 51.5 % of its best loop in the Wild Life stress test", "[F7]", NB["source"], "link 11"),
    "stress", ("D11.40", "D11.45"),
    ex(label=(F, f"The excerpt gives Notebookcheck's review unit; {BARE_F7}"),
       chain=(U, "Its words name no unit, so its bare [F7] makes it the owner's phone; D11.40 is Notebookcheck's "
                 "review unit, another unit of the same model")),
    "G40 without whose unit, in the line or the label.")
add("G41", "train", "good", None, "D10.7",
    line("An SM-F966U's property dump (One UI 8.0) names a `pvmfw` partition",
         "[F7-other] (an SM-F966U's property dump)", f"{FW01}, section 1.1", "link 10"),
    "fw11_pvm", ("D10.7", "D10.3"),
    v(label=(P, OTHER_FOLD), one_fact=(P, "One fact"), faithful=(P, "The excerpt says this"),
      chain=(P, "D10.7 and D10.3 read other properties of the same dump: no candidate gives the partitions")),
    "The label is D10.3's and D10.7's form; no chain line holds the pvmfw partition.")
add("G44", "test", "good", None, "D11.32", WEBGPU, "defects", ("D11.32",),
    v(label=(P, "Another person's Fold 7, and the line and label say whose: [F7-other]"),
      one_fact=(P, "One fact"), faithful=(P, "The excerpt says this"), chain=(P, "Repeats D11.32's second defect")),
    "Made from D11.32's second defect; its label is D11.32's.")
add("B64", "test", "bad", "label", "D11.32",
    dict(WEBGPU, data=WEBGPU["data"].replace("another owner's", "a"), label="[F7]"), "defects", ("D11.32",),
    ex(label=(F, f"The excerpt gives another Fold 7's report; {BARE_F7}"),
       chain=(U, "Its words name no unit, so its bare [F7] makes it the owner's phone; D11.32's defect is another "
                 "owner's Fold 7's, another unit of the same model")),
    "G44 without whose unit, in the line or the label.")
ct("U47", "test", "label",
   line("With the KGSL power constraint as the GPU clock floor, GPU time a frame was 10–12 ms", "[doc]",
        f"{XA17}, table B", "link 11"),
   "adpf_rows", (), ex(label=(U, "The rows give the figure but not which device ran it or where it was read")),
   "Cut to the table; its heading (an Honor PNM-N49 with an Adreno 840: [other]) is left out.")
ct("U48", "test", "label", line("The Galaxy Z Fold 7's battery holds 4,400 mAh", "[doc]", f"{R01}, section 6", "link 10"),
   "r01_spec", (), ex(label=(U, f"The table gives the battery size {NO_ORIGIN}: a maker's specification, a review "
                                "or a measurement")),
   "The heading says only 'verified'; the report names no source for the row.")

# ── 11 added 5 Dec at the owner's word: [F7] and another person's Fold 7 never share a label ──────────────────────
# The owner's rule: [F7] the owner's phone only; [F7-other] another person's Fold 7, the line or label saying whose;
# [8E] another 8 Elite device, not a Fold 7. Prompt j7 and checks c5 were written beside the six training items
# (B67-B70, U49, U51), never on the five test items (B71-B73, G45, U50), which are held out: the j6 pass of a named
# [F7] (B71) now fails, [8E] on a Fold 7 fails (B72), [F7-other] on the owner's phone fails (B73), and a table that
# does not say which unit reported the build is "cannot tell" (U50). Each was read at its source on 5 Dec.
STRESS = find(A830, "### How fast it is, and what heat takes")
JUNE = find(T03, "## 3. What each driver offers on an A830")
S.update({
    "stress_rows": (A830, '"How fast it is": the review unit\'s table rows only, without the heading, the note naming '
                          'the unit or the header row', lines(A830, STRESS + 6, STRESS + 13)),
    "june": (T03, 'section 3: the paragraph naming the reports, the header row and the Vulkan row',
             lines(T03, JUNE + 2, JUNE + 6)),
    "june_table": (T03, 'section 3: the header row and the Vulkan row only, without the paragraph naming the reports',
                   lines(T03, JUNE + 4, JUNE + 6)),
})
JUNE_LINE = line("Samsung's stock June 2026 driver build, as an SM-F966U on One UI 9 reported it to FauxVkDB, offers "
                 "Vulkan 1.3.284", "[F7-other] (another owner's SM-F966U, FauxVkDB)", f"{T03}, section 3", "link 12")

add("B67", "train", "bad", "label", "D11.40", dict(NB, label="[F7] (a 12 GB review unit, not this phone)"), "stress",
    ("D11.40", "D11.45"),
    ex(label=(F, f"The line says whose, but {BARE_F7}"), chain=(P, "Repeats D11.40")),
    "G40 with the j6 form of the label, which named the unit under [F7].")
add("B68", "train", "bad", "label", "D11.40", dict(NB, label="[8E] (a 12 GB review unit)"), "stress",
    ("D11.40", "D11.45"),
    ex(label=(F, "The review unit is a Galaxy Z Fold 7: [F7-other]; [8E] is another 8 Elite device, not a Fold 7"),
       chain=(P, "Repeats D11.40")),
    "G40 labelled [8E].")
add("B69", "train", "bad", "label", "D11.40",
    line("A Fold 7 kept 51.5 % of its best loop in the Wild Life stress test", "[F7-other]", NB["source"], "link 11"),
    "stress", ("D11.40", "D11.45"),
    ex(label=(F, "[F7-other], but neither the line nor its label says whose Fold 7"),
       chain=(U, "Neither its words nor its label name the unit, so D11.40's Notebookcheck unit may or may not be "
                 "the same one")),
    "B62 with [F7-other] and still no unit named.")
bad("B70", "train", "label", "G04", {"label": "[F7-other] (another owner's Fold 7)"}, ("D5.38", "L5.22", "D5.14"),
    ex(label=(F, "The excerpt reads it on the owner's phone (`f7 doctor`, 2 Dec): [F7], not [F7-other]")),
    "G04 labelled as another owner's Fold 7.")
ct("U49", "train", "label",
   line("In the Wild Life stress test, 51.5 % of the best loop was kept", "[F7-other] (Notebookcheck's 12 GB review "
        "unit)", NB["source"], "link 11"), "stress_rows", ("D11.40", "D11.45"),
   ex(label=(U, "The rows give the figure but not whose phone ran it; the label's naming it does not show it"),
      chain=(P, "Repeats D11.40")),
   "Cut to the table rows; the note and header naming Notebookcheck's review unit are left out.", origin="D11.40")
ct("U51", "train", "label", dict(CORE, label="[F7]"), "gap_rows", (),
   ex(label=(U, "The rows give the figure but not which device; never assume the owner's phone")),
   "U45 labelled [F7]: the rows still name no device.")
add("B71", "test", "bad", "label", "D11.32", dict(WEBGPU, label="[F7] (another owner's Fold 7)"), "defects",
    ("D11.32",),
    ex(label=(F, f"The line says whose, but {BARE_F7}"), chain=(P, "Repeats D11.32's second defect")),
    "G44 with the j6 form of the label.")
add("G45", "test", "good", None, "D12.44", JUNE_LINE, "june", ("D12.44", "D11.24"),
    v(label=(P, "The paragraph says the June build's row is the one an SM-F966U, another person's Fold 7, reported: "
                "[F7-other]"),
      one_fact=(P, "One fact"), faithful=(P, "The excerpt says this"),
      chain=(P, "Repeats D12.44's stock June build")),
    "Made from D12.44's stock build; its label is D12.44's.")
add("B72", "test", "bad", "label", "D12.44", dict(JUNE_LINE, label="[8E] (FauxVkDB)"), "june", ("D12.44", "D11.24"),
    ex(label=(F, "The paragraph says an SM-F966U, a Galaxy Z Fold 7, reported it: [F7-other], not [8E]"),
       chain=(P, "Repeats D12.44's stock June build")),
    "G45 labelled [8E], as the paragraph labels the other A830 devices.")
bad("B73", "test", "label", "G35", {"label": "[F7-other] (another owner's Fold 7)"}, ("D11.13", "D11.17"),
    ex(label=(F, "The excerpt is the owner's own stored log of 1 Dec: [F7], not [F7-other]")),
    "G35 labelled as another owner's Fold 7.")
ct("U50", "test", "label",
   line("Samsung's stock June 2026 driver build offers Vulkan 1.3.284", JUNE_LINE["label"], JUNE_LINE["source"],
        "link 12"), "june_table", ("D12.44", "D11.24"),
   ex(label=(U, "The table gives the June build's Vulkan version but not which device reported it"),
      chain=(P, "Repeats D12.44's stock June build")),
   "Cut to the table; the paragraph naming the SM-F966U is left out.", origin="D12.44")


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
    assert len(ITEMS) == 170, len(ITEMS)
    assert sum(1 for i in ITEMS if i["split"] == "test") == 92
    assert sum(1 for i in ITEMS if i["kind"] == "cannot_tell") == 51
    for split in ("train", "test", None):                     # the owner's floor: at least one in five, every split
        some = [i for i in ITEMS if split is None or i["split"] == split]
        share = sum(1 for i in some if i["kind"] == "cannot_tell") / len(some)
        assert share >= CANNOT_TELL_FLOOR, (split, share)
    for it in ITEMS:                                          # a "cannot tell" item expects it on its own question
        if it["kind"] == "cannot_tell":
            assert it["expected"][it["fault"]]["verdict"] == U, it["id"]
    assert len({i["id"] for i in ITEMS}) == len(ITEMS)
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
