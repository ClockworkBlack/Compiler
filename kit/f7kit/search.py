"""Ranked word search for the chain's lines and the lines staged in chain-inbox/.

A word matches its other forms, not only its letters:

- its stem: 'flickering' finds 'flicker', 'throttled' finds 'throttling' (Porter's stemmer, below);
- its other spelling: the chain is written in British English, so 'vapor' finds 'vapour', 'color' 'colour',
  'optimize' 'optimise' and 'analyze' 'analyse' (SPELLINGS, and the -ize and -yse rules in `canon`);
- its parts: 'wave64' finds '64-wide waves' through 'wave' and '64', and 'anticheat' finds 'Anti-Cheat';
- the other names in SYNONYMS: 'dx12' finds 'DirectX 12', 'fps' finds 'frame rate'.

Lines that hold every word come first, ranked by BM25 (Robertson and Zaragoza, 2009), the text column weighted
over the cells that say where a line comes from. When no line holds every word, the lines that hold the most of
them are given instead, and the result says so. Which lines still stand is the caller's to sort (chain.Chain.search).

Standard library only, Python 3.9 and later. Nothing is cached on disk: an index is built in memory from the text it
is given, so it is always what the files say now.
"""

from __future__ import annotations

import math
import re
import unicodedata
from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple

# ── Porter's stemmer ─────────────────────────────────────────────────────────
# M. F. Porter, "An algorithm for suffix stripping", Program 14(3), 1980, as in his reference implementation
# (tartarus.org/martin/PorterStemmer), with its two marked departures: 'bli' to 'ble' and 'logi' to 'log' in step 2,
# and words of one or two letters left alone.


class _Porter:
    def __init__(self) -> None:
        self.b = ""
        self.k = 0
        self.j = 0

    def cons(self, i: int) -> bool:
        ch = self.b[i]
        if ch in "aeiou":
            return False
        if ch == "y":
            return True if i == 0 else not self.cons(i - 1)
        return True

    def m(self) -> int:
        """The number of vowel-consonant sequences in b[0..j]."""
        n, i = 0, 0
        while True:
            if i > self.j:
                return n
            if not self.cons(i):
                break
            i += 1
        i += 1
        while True:
            while True:
                if i > self.j:
                    return n
                if self.cons(i):
                    break
                i += 1
            i += 1
            n += 1
            while True:
                if i > self.j:
                    return n
                if not self.cons(i):
                    break
                i += 1
            i += 1

    def vowel_in_stem(self) -> bool:
        return any(not self.cons(i) for i in range(0, self.j + 1))

    def doublec(self, j: int) -> bool:
        return j >= 1 and self.b[j] == self.b[j - 1] and self.cons(j)

    def cvc(self, i: int) -> bool:
        if i < 2 or not self.cons(i) or self.cons(i - 1) or not self.cons(i - 2):
            return False
        return self.b[i] not in "wxy"

    def ends(self, s: str) -> bool:
        n = len(s)
        if s[-1] != self.b[self.k] or n > self.k + 1 or self.b[self.k - n + 1:self.k + 1] != s:
            return False
        self.j = self.k - n
        return True

    def setto(self, s: str) -> None:
        self.b = self.b[:self.j + 1] + s + self.b[self.j + len(s) + 1:]
        self.k = self.j + len(s)

    def r(self, s: str) -> None:
        if self.m() > 0:
            self.setto(s)

    def step1ab(self) -> None:
        if self.b[self.k] == "s":
            if self.ends("sses"):
                self.k -= 2
            elif self.ends("ies"):
                self.setto("i")
            elif self.b[self.k - 1] != "s":
                self.k -= 1
        if self.ends("eed"):
            if self.m() > 0:
                self.k -= 1
        elif (self.ends("ed") or self.ends("ing")) and self.vowel_in_stem():
            self.k = self.j
            if self.ends("at"):
                self.setto("ate")
            elif self.ends("bl"):
                self.setto("ble")
            elif self.ends("iz"):
                self.setto("ize")
            elif self.doublec(self.k):
                self.k -= 1
                if self.b[self.k] in "lsz":
                    self.k += 1
            elif self.m() == 1 and self.cvc(self.k):
                self.setto("e")

    def step1c(self) -> None:
        if self.ends("y") and self.vowel_in_stem():
            self.b = self.b[:self.k] + "i" + self.b[self.k + 1:]

    _STEP2 = {"a": (("ational", "ate"), ("tional", "tion")),
              "c": (("enci", "ence"), ("anci", "ance")),
              "e": (("izer", "ize"),),
              "l": (("bli", "ble"), ("alli", "al"), ("entli", "ent"), ("eli", "e"), ("ousli", "ous")),
              "o": (("ization", "ize"), ("ation", "ate"), ("ator", "ate")),
              "s": (("alism", "al"), ("iveness", "ive"), ("fulness", "ful"), ("ousness", "ous")),
              "t": (("aliti", "al"), ("iviti", "ive"), ("biliti", "ble")),
              "g": (("logi", "log"),)}
    _STEP3 = {"e": (("icate", "ic"), ("ative", ""), ("alize", "al")),
              "i": (("iciti", "ic"),),
              "l": (("ical", "ic"), ("ful", "")),
              "s": (("ness", ""),)}
    _STEP4 = {"a": ("al",), "c": ("ance", "ence"), "e": ("er",), "i": ("ic",), "l": ("able", "ible"),
              "n": ("ant", "ement", "ment", "ent"), "o": ("ion", "ou"), "s": ("ism",), "t": ("ate", "iti"),
              "u": ("ous",), "v": ("ive",), "z": ("ize",)}

    def step2(self) -> None:
        for suffix, to in self._STEP2.get(self.b[self.k - 1], ()):
            if self.ends(suffix):
                self.r(to)
                return

    def step3(self) -> None:
        for suffix, to in self._STEP3.get(self.b[self.k], ()):
            if self.ends(suffix):
                self.r(to)
                return

    def step4(self) -> None:
        for suffix in self._STEP4.get(self.b[self.k - 1], ()):
            if self.ends(suffix):
                if suffix == "ion" and (self.j < 0 or self.b[self.j] not in "st"):
                    continue
                if self.m() > 1:
                    self.k = self.j
                return

    def step5(self) -> None:
        self.j = self.k
        if self.b[self.k] == "e":
            a = self.m()
            if a > 1 or (a == 1 and not self.cvc(self.k - 1)):
                self.k -= 1
        if self.b[self.k] == "l" and self.doublec(self.k) and self.m() > 1:
            self.k -= 1

    def stem(self, word: str) -> str:
        if len(word) <= 2:
            return word
        self.b, self.k, self.j = word, len(word) - 1, 0
        self.step1ab()
        if self.k > 0:
            self.step1c()
            self.step2()
            self.step3()
            self.step4()
            self.step5()
        return self.b[:self.k + 1]


_PORTER = _Porter()
_STEMS: Dict[str, str] = {}


def porter(word: str) -> str:
    """Porter's stem of a lower-case word of letters a to z."""
    s = _STEMS.get(word)
    if s is None:
        s = _STEMS[word] = _PORTER.stem(word)
    return s


# ── spelling ─────────────────────────────────────────────────────────────────
# The chain is written in British English. Each pair is (American, British); a word and its inflections map through
# their stems, so 'colors' and 'colored' find 'colour' too. Only pairs whose stems collide with no other word: not
# liter/litre ('literal'), analog/analogue ('analogous') or meter/metre (a meter is a device in both).
SPELLINGS = (
    ("vapor", "vapour"), ("color", "colour"), ("behavior", "behaviour"), ("favor", "favour"),
    ("favorite", "favourite"), ("honor", "honour"), ("labor", "labour"), ("neighbor", "neighbour"),
    ("rumor", "rumour"), ("humor", "humour"), ("flavor", "flavour"), ("odor", "odour"), ("armor", "armour"),
    ("harbor", "harbour"), ("endeavor", "endeavour"), ("vigor", "vigour"), ("rigor", "rigour"),
    ("savior", "saviour"), ("gray", "grey"), ("center", "centre"), ("fiber", "fibre"), ("defense", "defence"),
    ("offense", "offence"), ("license", "licence"), ("catalog", "catalogue"), ("dialog", "dialogue"),
    ("aluminum", "aluminium"), ("artifact", "artefact"), ("mold", "mould"), ("program", "programme"),
)
# -ise to -ize before stemming (Porter's step 4 strips -ize, not -ise): optimise, optimised, optimising, optimisation.
_ISE = re.compile(r"^(\w{3,}[^aeiou])is(e|es|ed|ing|ation|ations|er|ers)$")
# -yze to -yse: analyze, analyzed, paralyzing.
_YZE = re.compile(r"^(\w+)yz(e|es|ed|ing|er|ers)$")


def _british(stem: str) -> str:
    return _US_STEM.get(stem, stem)


_US_STEM: Dict[str, str] = {}


def canon(word: str) -> str:
    """The form a lower-case word is indexed and searched by: its British spelling, then its stem. Numbers and words
    with digits are kept as they are."""
    if not word.isalpha():
        return word
    w = _ISE.sub(r"\1iz\2", word) if len(word) >= 7 else word
    w = _YZE.sub(r"\1ys\2", w)
    return _british(porter(w))


for _us, _uk in SPELLINGS:
    _US_STEM[porter(_us)] = porter(_uk)


# ── tokens ───────────────────────────────────────────────────────────────────

# A run of letters and digits; digits may continue with '.' or ',' and more digits (0.80, 512.800.39, 1,996), and a
# chain ID keeps its dot (D5.3).
_TOKEN = re.compile(r"[a-z0-9]+(?:[.,][0-9]+)*")
_THOUSANDS = re.compile(r"^\d{1,3}(?:,\d{3})+$")
_ID = re.compile(r"^[dlcsbom]\d+\.\d+$")
_PARTS = re.compile(r"[a-z]+|[0-9]+(?:\.[0-9]+)*")
_HYPHENED = re.compile(r"[a-z]+(?:-[a-z]+)+")
STOPWORDS = frozenset("""
a an the of in on at to for from by with and or nor not no is are was were be been being it its this that these
those as if so do does did done what which why how when where who whom whose there their they them than then can
could would should will shall may might must has have had about into onto over under per we our us you your i me my
he she his her s t vs via also any each other such only own same too very just
""".split())


_LETTER_HYPHEN = re.compile(r"\b([a-z])-([a-z]{2,})")


def plain(text: str) -> str:
    """Lower case, accents taken off, typographic apostrophes made plain, and a single letter joined to the word it
    is hyphened to (V-Sync is vsync, e-mail email)."""
    text = unicodedata.normalize("NFKD", text.lower())
    text = "".join(ch for ch in text if not unicodedata.combining(ch)).replace("’", "'")
    return _LETTER_HYPHEN.sub(r"\1\2", text)


def _pieces(raw: str) -> List[str]:
    """The tokens of one run: thousands separators dropped (1,996 is 1996), a comma list split (1,2)."""
    if "," in raw:
        if _THOUSANDS.match(raw):
            return [raw.replace(",", "")]
        out: List[str] = []
        for p in raw.split(","):
            out += [p] if p else []
        return out
    return [raw]


def words(text: str) -> List[str]:
    """The searchable words of a text, in order: lower case, numbers kept whole, single letters left out."""
    out: List[str] = []
    for raw in _TOKEN.findall(plain(text)):
        for t in _pieces(raw):
            if len(t) > 1 or t.isdigit():
                out.append(t)
    return out


def parts(token: str) -> List[str]:
    """The letter and digit parts of a word that mixes them (wave64: wave, 64), each of two characters or more; none
    for a chain ID or a word that does not mix them."""
    if _ID.match(token) or token.isalpha() or token.replace(".", "").isdigit():
        return []
    return [p for p in _PARTS.findall(token) if len(p) > 1]


def terms(text: str, stop: bool = True) -> List[str]:
    """The canonical terms of a text, in order; stopwords left out unless stop is False."""
    return [canon(w) for w in words(text) if not (stop and w in STOPWORDS)]


# ── synonyms ─────────────────────────────────────────────────────────────────
# Names for one thing. A word or phrase in a group also finds the group's other names; a phrase of several words must
# appear with its words next to each other. Every group has at least one name the chain or the inbox uses
# (kit/tests/test_search.py checks it).
SYNONYMS: Tuple[Tuple[str, ...], ...] = (
    ("wave64", "64-wide", "wave size 64"),
    ("wave128", "128-wide", "wave size 128"),
    ("fps", "frame rate", "frames a second", "frames per second", "framerate"),
    ("dx12", "d3d12", "directx 12", "direct3d 12"),
    ("dx11", "d3d11", "directx 11", "direct3d 11"),
    ("dx9", "d3d9", "directx 9", "direct3d 9"),
    ("a830", "adreno 830"),
    ("a840", "adreno 840"),
    ("a750", "adreno 750"),
    ("a740", "adreno 740"),
    ("gamenative", "game native"),
    ("banana native", "bananative"),
    ("one ui", "oneui"),
    ("ocarina", "oot", "ocarina of time"),
    ("ship of harkinian", "soh"),
    ("switch 2", "switch2"),
    ("gta v", "gtav", "gta5", "gta 5", "grand theft auto"),
    ("vsync", "v-sync", "vertical sync"),
    ("frame generation", "framegen", "frame gen"),
    ("swapchain", "swap chain"),
    ("temperature", "temp"),
    ("frequency", "freq"),
    ("dew point", "condensation"),
    ("cool start", "cold start"),
    ("zram", "compressed ram", "memory compression"),
    ("throttle", "thermal limit"),
    ("bug", "fault", "defect"),          # the chain says 'the alpha fault' and 'the KGSL alpha bug' for one thing
)


def _phrase(expr: str) -> Tuple[str, ...]:
    return tuple(terms(expr))


def _group_index() -> Dict[Tuple[str, ...], int]:
    index: Dict[Tuple[str, ...], int] = {}
    for n, group in enumerate(SYNONYMS):
        for expr in group:
            for form in {_phrase(expr), tuple(canon(w) for w in words(expr.replace("-", "")))}:
                if form:
                    index.setdefault(form, n)
    return index


_GROUPS = _group_index()
_LONGEST = max(len(k) for k in _GROUPS)


# ── a query ──────────────────────────────────────────────────────────────────

@dataclass
class Alt:
    """One way a query word can be present in a line: every term in it (next to each other when adjacent)."""
    terms: Tuple[str, ...]
    adjacent: bool
    factor: float
    how: str          # "word", "parts" or "synonym"
    shown: str = ""   # the name it came from, for the reader


@dataclass
class Unit:
    """One word (or phrase of the synonym table) of a query, and every way it may be present."""
    typed: str
    alts: List[Alt] = field(default_factory=list)

    def note(self) -> str:
        """How the unit was widened, for the reader: the other spelling, synonyms and parts; empty when it was not."""
        extra = [a.shown for a in self.alts if a.how in ("synonym", "parts") and a.shown]
        bits = ["either spelling"] if any(respelled(w) for w in words(self.typed)) else []
        if extra:
            bits.append("also " + ", ".join(dict.fromkeys(extra)))
        return f"{self.typed} ({'; '.join(bits)})" if bits else ""


_UK_STEMS = set(_US_STEM.values())
_IZE = re.compile(r"\w{3,}[^aeiou](?:iz|is)(e|es|ed|ing|ation|ations|er|ers)$")
_YSE = re.compile(r"\w+(?:yz|ys)(e|es|ed|ing|er|ers)$")


def respelled(word: str) -> bool:
    """Does a typed word have a second spelling that counts as the same word (vapor and vapour, optimise and
    optimize, analyse and analyze)?"""
    if not word.isalpha():
        return False
    s = porter(word)
    return s in _US_STEM or s in _UK_STEMS or bool(len(word) >= 7 and _IZE.match(word)) or bool(_YSE.match(word))


def parse(query: Sequence[str]) -> List[Unit]:
    """The units of a query typed as words: stopwords dropped (unless nothing else is left), phrases of the synonym
    table kept together, each unit with its forms."""
    typed = [w for w in query if words(w)]
    meaningful = [w for w in typed if any(t not in STOPWORDS for t in words(w))]
    keep_stop = not meaningful
    typed = typed if keep_stop else meaningful
    units: List[Unit] = []
    i = 0
    while i < len(typed):
        # the longest run of typed words that is a name in the synonym table
        hit = None
        for n in range(min(_LONGEST, len(typed) - i), 1, -1):
            form = tuple(t for w in typed[i:i + n] for t in terms(w, stop=not keep_stop))
            if form in _GROUPS:
                hit = (n, form)
                break
        if hit:
            n, form = hit
            unit = Unit(" ".join(typed[i:i + n]))
            unit.alts.append(Alt(form, True, 1.0, "word"))
            _add_synonyms(unit, form)
            units.append(unit)
            i += n
            continue
        units.append(_unit(typed[i], keep_stop))
        i += 1
    return units


def _unit(word: str, keep_stop: bool) -> Unit:
    unit = Unit(word)
    every = words(word)
    ws = every if keep_stop else ([w for w in every if w not in STOPWORDS] or every)
    own = tuple(canon(w) for w in ws)
    joined = "".join(every)
    compound = len(every) > 1 and joined.isalpha()           # anti-cheat: also anticheat
    if not (compound and len(ws) == 1):                      # in-game: ingame only, never every line with 'game'
        unit.alts.append(Alt(own, len(own) > 1, 1.0, "word"))
    if compound:
        unit.alts.append(Alt((canon(joined),), False, 1.0, "word"))
    if len(ws) == 1:
        p = parts(ws[0])
        if len(p) >= 2:                                      # wave64: wave and 64, anywhere in the line
            unit.alts.append(Alt(tuple(canon(x) for x in p), False, 0.9, "parts", " and ".join(p)))
    _add_synonyms(unit, own)
    if compound:
        _add_synonyms(unit, (canon(joined),))
    return unit


def _add_synonyms(unit: Unit, form: Tuple[str, ...]) -> None:
    n = _GROUPS.get(form)
    if n is None:
        return
    have = {a.terms for a in unit.alts}
    for expr in SYNONYMS[n]:
        t = _phrase(expr)
        if t and t not in have:
            unit.alts.append(Alt(t, len(t) > 1, 0.85, "synonym", expr))
            have.add(t)


# ── an index ─────────────────────────────────────────────────────────────────

@dataclass
class Hit:
    key: str
    score: float
    matched: int      # how many of the query's units the document holds
    units: int


class Index:
    """BM25 over documents made of weighted fields. A document is a key and a list of (text, weight)."""

    K1 = 1.2
    B = 0.75

    def __init__(self, docs: Iterable[Tuple[str, Sequence[Tuple[str, float]]]]):
        self.tf: Dict[str, Dict[str, float]] = {}
        self.bigrams: Dict[str, Set[Tuple[str, str]]] = {}
        self.length: Dict[str, float] = {}
        df: Dict[str, int] = {}
        for key, fields in docs:
            tf: Dict[str, float] = {}
            pairs: Set[Tuple[str, str]] = set()
            length = 0.0
            for text, weight in fields:
                if not text or weight <= 0:
                    continue
                ws = words(text)
                stream = []
                for w in ws:
                    t = canon(w)
                    tf[t] = tf.get(t, 0.0) + weight
                    length += weight
                    for p in parts(w):
                        c = canon(p)
                        tf[c] = tf.get(c, 0.0) + weight * 0.5
                    if w not in STOPWORDS:
                        stream.append(t)
                for m in _HYPHENED.finditer(plain(text)):      # Anti-Cheat: also anticheat
                    c = canon(m.group(0).replace("-", ""))
                    tf[c] = tf.get(c, 0.0) + weight * 0.5
                pairs.update(zip(stream, stream[1:]))
            self.tf[key] = tf
            self.bigrams[key] = pairs
            self.length[key] = length
            for t in tf:
                df[t] = df.get(t, 0) + 1
        self.n = len(self.tf)
        self.avg = (sum(self.length.values()) / self.n) if self.n else 1.0
        self.idf = {t: math.log(1 + (self.n - d + 0.5) / (d + 0.5)) for t, d in df.items()}

    def _bm25(self, key: str, term: str) -> float:
        f = self.tf[key].get(term, 0.0)
        if not f:
            return 0.0
        norm = self.K1 * (1 - self.B + self.B * self.length[key] / (self.avg or 1.0))
        return self.idf.get(term, 0.0) * f * (self.K1 + 1) / (f + norm)

    def _holds(self, key: str, alt: Alt) -> bool:
        tf = self.tf[key]
        if not all(t in tf for t in alt.terms):
            return False
        if alt.adjacent and len(alt.terms) > 1:
            pairs = self.bigrams[key]
            return all(p in pairs for p in zip(alt.terms, alt.terms[1:]))
        return True

    def unit_score(self, key: str, unit: Unit) -> float:
        """The best score of any form of the unit in the document; 0 when none is present."""
        best = 0.0
        for alt in unit.alts:
            if self._holds(key, alt):
                s = alt.factor * sum(self._bm25(key, t) for t in alt.terms) / len(alt.terms)
                best = max(best, s or 1e-9)
        return best

    def search(self, units: List[Unit], keys: Optional[Iterable[str]] = None) -> List[Hit]:
        """Every document holding at least one unit, unsorted. A phrase typed word by word ranks higher when its
        words stand next to each other."""
        hits = []
        for key in (self.tf if keys is None else keys):
            if key not in self.tf:
                continue
            scores = [self.unit_score(key, u) for u in units]
            matched = sum(1 for s in scores if s > 0)
            if not matched:
                continue
            score = sum(scores)
            pairs = self.bigrams[key]
            near = sum(1 for a, b in zip(units, units[1:])
                       if any((x, y) in pairs for x in a.alts[0].terms[-1:] for y in b.alts[0].terms[:1]))
            hits.append(Hit(key, score * (1 + 0.25 * near), matched, len(units)))
        return hits


def substring_match(text: str, query: Sequence[str]) -> bool:
    """The search until 5 Dec 2026: every word, as written, somewhere in the text (case ignored)."""
    hay = text.lower()
    return all(w.lower() in hay for w in query)


def holds(text: str, query: Sequence[str]) -> bool:
    """Does one text hold every word of a query, in any of the word's forms?"""
    units = parse(list(query))
    if not units:
        return True
    one = Index([("text", [(text, 1.0)])])
    return all(one.unit_score("text", u) > 0 for u in units)
