"""Checks a script can make on a staged line, beside the judge's answers (kit/f7kit/judge.py).

A model's verdict can be wrong in ways a script can see exactly: a figure the source does not hold, a unit the
source gives and the line drops, a line that calls something untested while a chain line records it. These checks
never pass a line on their own. Each gives, per question, one of:

    "fail"  the script is sure the line is wrong (only for a unit the source gives and the line drops);
    "veto"  the script found a reason to doubt a "pass": the judge's pass becomes "cannot tell", for a person;
    ""      nothing found.

`combine` puts the judge's two answers and these checks together into the final verdict. Version CHECKS_VERSION
is logged with every verdict, so a change here re-grades nothing by itself but shows in the logs.
"""
from __future__ import annotations

import re
from typing import Dict, List, Optional, Tuple

CHECKS_VERSION = "c6"    # c2: the label check reads the best-matching row; c3: units written out in words;
                         # c4 (5 Dec): [F7] on another person's Fold 7 needs the line to say whose;
                         # c5 (5 Dec): [F7] the owner's phone only, [F7-other] another Fold 7, [8E] not a Fold 7;
                         # c6 (5 Dec): [doc] on a hardware figure from a bare table that names no document
PASS, FAIL, UNSURE = "pass", "fail", "cannot tell"

# Units of measure only: a word after a figure ("15 steps", "660 tests") is a count's noun, not a unit, and a line
# may put it elsewhere ("15 GPU clock steps"), so it is never checked.
UNITS = ("ms", "µs", "ns", "s", "min", "fps", "Hz", "kHz", "MHz", "GHz", "W", "mW", "mA", "mAh", "V", "°C", "%",
         "bytes", "KB", "KiB", "MB", "MiB", "GB", "GiB", "TB", "GB/s", "MB/s")
_UNIT_RE = "|".join(sorted((re.escape(u) for u in UNITS), key=len, reverse=True))
# A unit written out ("a 15-minute route", "3 seconds", "40 per cent") is the same unit as its symbol.
WORD_UNITS = (("ms", r"milliseconds?"), ("s", r"seconds?"), ("min", r"minutes?"), ("%", r"per ?cent"),
              ("°C", r"degrees(?: C| Celsius)?"), ("W", r"watts?"), ("MHz", r"megahertz"), ("GB", r"gigabytes?"))
_WORD_RE = re.compile(r"[\s-]?(" + "|".join(w for _, w in WORD_UNITS) + r")\b", re.I)
# A figure: 1,234.5 or 12 or 0.4; not part of an ID such as D12.3, !46640, a hash or a version such as 26.1.0.
FIG = re.compile(r"(?<![\w.!#/-])(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)(?![\w.]*\d\.\d)(?![\w])")
VERSIONISH = re.compile(r"\d+\.\d+\.\d+|0x[0-9a-f]+|[0-9a-f]{7,}", re.I)
LABEL = re.compile(r"\[(F7-other|F7|8E|other|doc|vendor|report|inferred|lead)\b[^\]]*\]")
# The owner's rule (5 Dec): [F7] the owner's phone only; [F7-other] another person's Fold 7, the line or its label
# saying whose; [8E] another 8 Elite device, not a Fold 7. OTHER_UNIT finds the words that say whose another Fold 7
# was; F7_LABEL finds an F7 label of either kind in a source, F7_OWN the owner's kind only.
OTHER_UNIT = re.compile(r"review unit|reviewer'?s|reviewers|another (?:owner|unit|person|Galaxy Z Fold ?7|Fold ?7)|"
                        r"other owners|other Fold ?7s|other units|developer's|property dump|\bdump\b|Geekbench|"
                        r"DeviceInfoHW|FauxVkDB|Notebookcheck|GSMArena|telemetry|crowd|XDA|"
                        r"SM-F966(?:B|W|N|0|U(?!1))\b|not (?:this|the owner's) phone|someone else's", re.I)
F7_LABEL = re.compile(r"\[F7\b[^\]]*\]")
F7_OWN = re.compile(r"\[F7(?!-other)\b[^\]]*\]")
OWN_WORDS = re.compile(r"the owner's|this phone|the phone's own|its own log|\bf7 doctor\b|the 1 Dec(?:ember)? log|"
                       r"the 2 Dec(?:ember)? log|the DirectX 12 probe", re.I)
# A figure about hardware: a number with a unit of clock, rate, size, power, time, frame rate or temperature.
HW_FIGURE = re.compile(r"\d[\d,.]*\s*(?:(?:–|-|to)\s*[\d,.]+\s*)?(?:MHz|GHz|GB/s|GB|MB|GiB|MiB|KiB|mW|W|mAh|ms|fps|°C|"
                       r"nJ|V)(?![A-Za-z])")
# Words that name a document or code a figure was read in.
DOC_WORDS = re.compile(r"kernel|source|datasheet|spec(?:ification)?s?\b|page|release|notes?\b|commit|\bcode\b|header|"
                       r"manifest|documentation|document|says|wiki|calendar|readme|changelog|`[^`]+`|"
                       r"\.(?:c|h|py|kt|xml|json|ini|cfg|dtsi?)\b", re.I)
STALE_WORDS = re.compile(r"\b(untested|unchecked|unknown|unread|not (?:yet )?(?:read|tested|measured|checked|known|"
                         r"published|found|merged|released)|only one|the only|only by|by elimination|no \w+ (?:was|"
                         r"were|has been) (?:found|published|released)|none (?:is|was) (?:merged|released)|"
                         r"main only|never (?:run|tested|measured)|(?:is|are|stays|remains) (?:still )?open|could not (?:be )?confirm(?:ed)?)\b",
                         re.I)
SETTLED_WORDS = re.compile(r"\b(measured|reads?|read on|records?|recorded|logged|confirmed|merged|released|"
                           r"published|tested|ran|shows|staged|holds|second|since|answered|now)\b", re.I)
_STOP = set("""about after against also another because been before being between both does each from have into
just more most only other over same some such than that their them then there these they this those through under
very were what when where which while will with would the and for are but not was has had its it's one all""".split())


def norm(f: str) -> str:
    return f.replace(",", "")


def figures(text: str) -> List[str]:
    """The figures in a text that a reader would check against a source: no IDs, versions, hashes or years alone."""
    out = []
    masked = VERSIONISH.sub(" ", re.sub(r"\b[A-Z]{1,3}\d+\.\d+\b|[!#]\d+|`[^`]*`", " ", text))
    # numbers that are part of a name: Adreno 830, Gen 2, Odin 3, Pocket 6, Elite for Galaxy, API 35, r28
    masked = re.sub(rf"\b[A-Z][A-Za-z]*\s\d+(?!\s?(?:{_UNIT_RE})(?![A-Za-z]))(?:\s(?:Gen|Pro|Ultra|Max)\b)?", " ", masked)
    for m in FIG.finditer(masked):
        f = norm(m.group(1))
        if f.startswith("0") and "." not in f:
            continue                     # 05, 01: parts of dates or codes
        if "." not in f and int(f) < 10 and not re.match(rf"\s?(?:{_UNIT_RE})(?![A-Za-z])", masked[m.end():]):
            continue                     # a lone digit with no unit: a count or part of a name ("8 Gen 2")
        out.append(f)
    return out


def units_after(text: str, fig: str) -> List[str]:
    """The units that follow a figure in a text, each time it occurs (empty string where none follows)."""
    out = []
    plain = text.replace(",", "")
    for m in re.finditer(rf"(?<![\d.]){re.escape(fig)}(?![\d.]\d)", plain):
        after = plain[m.end():m.end() + 24]
        u = re.match(rf"\s?({_UNIT_RE})(?![A-Za-z])", after)
        if u:
            out.append(u.group(1))
            continue
        w = _WORD_RE.match(after)
        out.append(next((sym for sym, word in WORD_UNITS if w and re.fullmatch(word, w.group(1), re.I)), "") if w else "")
    return out


def _words(text: str) -> set:
    return {w for w in re.findall(r"[a-z0-9][a-z0-9.+-]{2,}", text.lower()) if w not in _STOP}


def _table_head(rows: List[str], at: int) -> str:
    """The header row of the table that holds row `at` (the row above its |---| line), or "" outside a table."""
    if at < 0 or not rows[at].lstrip().startswith("|"):
        return ""
    for k in range(at, 0, -1):
        if not rows[k].lstrip().startswith("|"):
            return ""
        if re.fullmatch(r"\s*\|?(?:\s*:?-{3,}:?\s*\|)+\s*:?-*:?\s*", rows[k]):
            return rows[k - 1]
    return ""


def check(line: str, label: str, source: str, candidates: List[Dict[str, str]]) -> Dict[str, Tuple[str, str]]:
    """{question: (effect, reason)} for one line. `source` is the excerpt the judge was given."""
    out: Dict[str, Tuple[str, str]] = {q: ("", "") for q in ("label", "one_fact", "faithful", "chain")}
    figs = figures(line)
    src = source or ""
    src_figs = set(figures(src)) | {norm(f) for f in re.findall(r"\d[\d,]*(?:\.\d+)?", src)}
    # faithful: every figure of the line must be in the excerpt, or the excerpt cannot back the line
    if src.strip():
        missing = [f for f in figs if f not in src_figs]
        if missing:
            out["faithful"] = ("veto", f"script: {', '.join(missing[:4])} not in the source excerpt")
    # one fact: a unit the source gives right after a figure, and the line drops
    dropped = []
    for f in dict.fromkeys(figs):
        src_units = {u for u in units_after(src, f) if u}
        line_units = set(units_after(line, f))
        if src_units and line_units == {""}:
            # the line never gives the figure a unit; a range "16.5 and 17.4 ms" counts the unit after the pair
            pair = re.search(rf"{re.escape(f)}\s*(?:,|and|to|–|-|or|against)\s*[\d.,]+\s*({_UNIT_RE})(?![A-Za-z])",
                             line.replace(",", ""))
            if not pair:
                dropped.append(f"{f} ({'/'.join(sorted(src_units))})")
    if dropped:
        out["one_fact"] = ("fail", f"script: the source gives a unit the line drops: {', '.join(dropped[:3])}")
    # label: the device classes. A line marked [F7] whose figure sits on a source row with one label, not the
    # owner's F7, or that the source gives as another Fold 7's; a line marked [F7-other] that does not say whose, or
    # whose figure the source gives as the owner's phone's; a line marked [8E] whose figure the source gives as another
    # Fold 7's. (Other mismatches are left to the judge: a row with several clauses often carries labels that belong
    # to other figures.)
    want = (LABEL.search(label or "") or [None, None])[1] if label else None
    labels_here = {m.group(1) for m in LABEL.finditer(label or "")}
    if want == "F7-other" and not OTHER_UNIT.search(f"{line} {label}") and not re.search(r"\[F7-other[:,]", label):
        out["label"] = ("veto", "script: [F7-other] and neither the line nor its label says whose Fold 7")
    if want in ("F7", "F7-other", "8E") and src.strip():
        # the row that holds the most of the line's figures is the one the line was read from; on a tie, or for a
        # line with no figures, the row that shares the most words with the line
        rows = src.splitlines()
        mine = _words(line)
        best, hits, at, shared = "", 0, -1, -1
        for k, row in enumerate(rows):
            n = len(set(figs) & {norm(x) for x in re.findall(r"\d[\d,]*(?:\.\d+)?", row)})
            w = len(mine & _words(row))
            if n > hits or (n == hits and w > shared):
                best, hits, at, shared = row, n, k, w
        context = best + "\n" + _table_head(rows, at)    # a table's header row can say whose column it is
        seen = {m.group(1) for m in LABEL.finditer(best)}
        found = hits or (not figs and shared >= 4)       # a line with no figures: four shared words find its row
        f7 = F7_LABEL.findall(context)
        # the source gives the figure as another Fold 7's: an [F7-other] label, or an older F7 label naming the unit
        theirs = found and bool(f7) and all(x.startswith("[F7-other") or OTHER_UNIT.search(x) for x in f7)
        # the source gives the figure as the owner's phone's: an [F7] label or the owner's words on its row, and no
        # word or label of another Fold 7 there
        ours = found and not theirs and not OTHER_UNIT.search(context) and "F7-other" not in seen \
            and bool(F7_OWN.search(context) or OWN_WORDS.search(best))
        if want == "F7" and "F7-other" not in labels_here:
            if hits and len(seen) == 1 and "F7" not in seen and not re.search(r"\bF7\b(?!-other)", best):
                out["label"] = ("veto", f"script: the source marks this figure [{seen.pop()}], not [F7]")
            elif theirs:
                out["label"] = ("veto", f"script: the source gives this figure as another Fold 7's ({f7[0]}): "
                                        f"[F7-other], not [F7]")
            elif OTHER_UNIT.search(label or ""):
                out["label"] = ("veto", "script: the label names another Fold 7 but reads [F7]: [F7-other]")
        elif want == "F7-other" and "F7" not in labels_here and ours:
            out["label"] = ("veto", "script: the source gives this figure as the owner's phone's: [F7], not "
                                    "[F7-other]")
        elif want == "8E" and "F7-other" not in labels_here and theirs and not (seen - {"F7-other", "F7"}):
            out["label"] = ("veto", f"script: the source gives this figure as another Fold 7's ({f7[0]}): "
                                    f"[F7-other], not [8E]")
    # label: [doc] on a hardware figure whose excerpt is a bare table naming no document or code: a table in a report
    # does not say where its figures came from (the judge's rule), so the label is unshown, not passed
    if want == "doc" and HW_FIGURE.search(line) and src.strip() and not DOC_WORDS.search(src) \
            and all(r.strip().startswith("|") for r in src.splitlines() if r.strip()):
        out["label"] = ("veto", "script: [doc] on a hardware figure from a table that names no document it was read in")
    # chain: a line that calls something untested or unknown, beside a chain line on the same thing that records it
    m = STALE_WORDS.search(line)
    if m and candidates:
        mine = _words(line)
        for c in candidates:
            text = c.get("text", "")
            if len(mine & _words(text)) >= 3 and SETTLED_WORDS.search(text):
                out["chain"] = ("veto", f"script: the line says '{m.group(0)}' and {c.get('id', 'a candidate')} "
                                        f"on the same subject reads as settled")
                break
    return out


def combine(first: Optional[Tuple[str, str]], second: Optional[Tuple[str, str]],
            script: Tuple[str, str]) -> Tuple[str, str, str]:
    """The final verdict on one question: (answer, reason, how). A pass needs two passes and no script doubt; a
    fail or cannot tell from the first answer stands; the script's sure fail overrides a pass."""
    effect, why = script
    v1, r1 = first if first else (UNSURE, "no answer")
    if effect == "fail":
        return FAIL, why, "script"
    if v1 != PASS:
        return v1, r1, "first"
    if second is None:
        return UNSURE, "no second opinion: graded again next run", "no second"
    v2, r2 = second
    if v2 != PASS:
        return UNSURE, f"split: first pass, second {v2} ({r2})", "split"
    if effect == "veto":
        return UNSURE, why, "script"
    return PASS, r1, "two passes"
