"""Whole-word phrase matching for keywords and rules.

The registry's words are plain phrases, not regular expressions, so anyone can edit them on a phone and no pattern
can make matching slow. A phrase matches when it appears in the text (any case, any run of spaces) and is not part
of a longer word: "A830" matches "the A830 GPU" but not "XA8301".
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

_SPACE = re.compile(r"\s+")
MAX_TEXT = 6000          # characters of a title and text that are searched


def norm(text: str) -> str:
    return _SPACE.sub(" ", text or "").strip().lower()


def _word_char(c: str) -> bool:
    return c.isalnum() or c == "_"


@dataclass(frozen=True)
class Phrase:
    text: str            # normalized
    shown: str           # as written in the registry

    def found_in(self, hay: str) -> bool:
        """`hay` must already be normalized."""
        p, start = self.text, 0
        if not p:
            return False
        left_word, right_word = _word_char(p[0]), _word_char(p[-1])
        while True:
            i = hay.find(p, start)
            if i < 0:
                return False
            j = i + len(p)
            ok_left = not left_word or i == 0 or not _word_char(hay[i - 1])
            ok_right = not right_word or j == len(hay) or not _word_char(hay[j])
            if ok_left and ok_right:
                return True
            start = i + 1


def phrases(words) -> list[Phrase]:
    out = []
    for w in words or []:
        w = str(w)
        n = norm(w)
        if n:
            out.append(Phrase(n, w.strip()))
    return out


@dataclass
class WordSet:
    """Words that make something count, optionally with a second set of which one must also be present."""
    words: list[Phrase] = field(default_factory=list)
    with_: list[Phrase] = field(default_factory=list)

    @classmethod
    def of(cls, spec) -> "WordSet":
        if isinstance(spec, dict):
            return cls(phrases(spec.get("words")), phrases(spec.get("with")))
        return cls(phrases(spec), [])

    def match(self, hay: str) -> list[str]:
        """The words found (as written in the registry), or [] when the set does not match. `hay` is normalized."""
        hits = [p.shown for p in self.words if p.found_in(hay)]
        if not hits:
            return []
        if self.with_ and not any(p.found_in(hay) for p in self.with_):
            return []
        return hits


def haystack(*parts: str) -> str:
    return norm(" ".join(p for p in parts if p))[:MAX_TEXT]
