"""Pratyahara interval expansion over the 14 Maheshvara (Shiva) Sutras.

Panini's Ashtadhyayi (1.1.71, adir antyena saheta) names a class of sounds
by an interval: the first sound plus a marker (anubandha/it) consonant
that closes a sutra in the ordered akshara-samamnaya list. The marker is
never part of the output. This module implements exactly that finite,
deterministic, lossless operation and measures its compression.

This is the buildable core identified by the Damru Protocol claim check
(docs/damru-protocol-claimcheck.md): pratyahara is a reversible interval
abbreviation -- a range/slice over an ordered list -- not a hash function
(hashes are fixed-size, one-way and lossy), not a binary system, and not
an LLM tokenizer (BPE is learned from corpus frequencies; nothing here is
learned, there is no corpus and no merge table).

CLAIM BOUNDARY
--------------
Finite formal benchmark of one grammatical abbreviation device only.
Not evidence that Sanskrit is a programming language, that the sutras
encode binary arithmetic, or that any part of this scheme is used in
ChatGPT or any modern tokenizer.
"""
from __future__ import annotations

import json

CLAIM_BOUNDARY = (
    "Finite formal benchmark of the pratyahara abbreviation device only; "
    "not a hash function, not a binary system, not an LLM tokenizer, and "
    "not evidence for Sanskrit as a programming or AGI language."
)

# (phonemes, marker) -- the marker is the closing it, never output.
SUTRAS: list[tuple[list[str], str]] = [
    (["a", "i", "u"], "Ṇ"),
    (["ṛ", "ḷ"], "K"),
    (["e", "o"], "Ṅ"),
    (["ai", "au"], "C"),
    (["ha", "ya", "va", "ra"], "Ṭ"),
    (["la"], "Ṇ"),
    (["ña", "ma", "ṅa", "ṇa", "na"], "M"),
    (["jha", "bha"], "Ñ"),
    (["gha", "ḍha", "dha"], "Ṣ"),
    (["ja", "ba", "ga", "ḍa", "da"], "Ś"),
    (["kha", "pha", "cha", "ṭha", "tha", "ca", "ṭa", "ta"], "V"),
    (["ka", "pa"], "Y"),
    (["śa", "ṣa", "sa"], "R"),
    (["ha"], "L"),
]

FLAT: list[str] = [p for phonemes, _ in SUTRAS for p in phonemes]  # 43, ha twice

# marker -> list of end positions (index just after the sutra's last phoneme)
MARKER_POSITIONS: dict[str, list[int]] = {}
_pos = 0
for _phonemes, _marker in SUTRAS:
    _pos += len(_phonemes)
    MARKER_POSITIONS.setdefault(_marker, []).append(_pos)


class AmbiguousPratyahara(ValueError):
    """Raised when a marker closes more than one sutra and no occurrence
    was specified (the documented aN ambiguity). A correct implementation
    must raise here, never silently pick one."""


def expand(
    start: str, marker: str, *, marker_occurrence: int | None = None
) -> list[str]:
    """Return FLAT[i:j] for start index i and the marker's end position j."""
    if start not in FLAT:
        raise ValueError(f"unknown start phoneme: {start!r}")
    if marker not in MARKER_POSITIONS:
        raise ValueError(f"unknown marker: {marker!r}")
    positions = MARKER_POSITIONS[marker]
    if len(positions) > 1 and marker_occurrence is None:
        raise AmbiguousPratyahara(
            f"marker {marker!r} closes {len(positions)} sutras; "
            "pass marker_occurrence (1-based) to disambiguate"
        )
    if marker_occurrence is not None:
        if not 1 <= marker_occurrence <= len(positions):
            raise ValueError(
                f"marker_occurrence {marker_occurrence} out of range for "
                f"marker {marker!r} ({len(positions)} occurrence(s))"
            )
        j = positions[marker_occurrence - 1]
    else:
        j = positions[0]
    i = FLAT.index(start)
    if j <= i:
        raise ValueError(
            f"marker {marker!r} ends at {j}, not after start {start!r} at {i}"
        )
    return FLAT[i:j]


def _parse_code(code: str) -> tuple[str, str]:
    """Split a code into (start phoneme, marker) by longest FLAT match."""
    for token in sorted(set(FLAT), key=len, reverse=True):
        if code.startswith(token) and len(code) - len(token) == 1:
            return token, code[len(token):]
    raise ValueError(f"cannot parse pratyahara code: {code!r}")


def expand_code(
    code: str, *, marker_occurrence: int | None = None
) -> list[str]:
    start, marker = _parse_code(code)
    return expand(start, marker, marker_occurrence=marker_occurrence)


def expand_unique(
    code: str, *, marker_occurrence: int | None = None
) -> list[str]:
    """expand_code with duplicates removed, order preserved."""
    seen: list[str] = []
    for p in expand_code(code, marker_occurrence=marker_occurrence):
        if p not in seen:
            seen.append(p)
    return seen


def compress_report(code: str, *, marker_occurrence: int | None = None) -> dict:
    """Compression of one pratyahara vs its explicit unique phoneme list.

    ``glyph_saving_pct`` compares glyphs with glyphs. A code is two symbols
    but not always two glyphs: haL is h, a, L.
    """
    unique = expand_unique(code, marker_occurrence=marker_occurrence)
    explicit_glyphs = sum(len(p) for p in unique)
    return {
        "code": code,
        "n_tokens": len(expand_code(code, marker_occurrence=marker_occurrence)),
        "n_unique": len(unique),
        "explicit_glyphs": explicit_glyphs,
        "code_symbols": 2,
        "code_glyphs": len(code),
        "ratio": f"{len(unique)}:1",
        "glyph_saving_pct": round((1 - len(code) / explicit_glyphs) * 100, 1),
    }


REGISTERED_CODES = ["aC", "aK", "haL", "jhaṢ", "jhaŚ", "aL"]


def build_audit() -> dict:
    reports = {code: compress_report(code) for code in REGISTERED_CODES}
    expansions = {
        code: expand_unique(code) for code in REGISTERED_CODES
    }
    try:
        expand("a", "Ṇ")
        ambiguity_raises = False
    except AmbiguousPratyahara:
        ambiguity_raises = True
    passed = (
        len(FLAT) == 43
        and len(set(FLAT)) == 42
        and expansions["aC"] == ["a", "i", "u", "ṛ", "ḷ", "e", "o", "ai", "au"]
        and len(expansions["haL"]) == 33
        and len(expansions["aL"]) == 42
        and reports["haL"]["glyph_saving_pct"] == 96.1
        and reports["aL"]["glyph_saving_pct"] == 97.7
        and ambiguity_raises
    )
    return {
        "schema": "gaugegap.pratyahara_audit.v1",
        "source": "Maheshvara Sutras / Ashtadhyayi 1.1.71 pratyahara rule",
        "flat_tokens": len(FLAT),
        "flat_unique": len(set(FLAT)),
        "expansions_unique": expansions,
        "compression": reports,
        "an_ambiguity_raises": ambiguity_raises,
        "passed": passed,
        "claim_boundary": CLAIM_BOUNDARY,
    }


if __name__ == "__main__":
    print(json.dumps(build_audit(), indent=2, ensure_ascii=False))
