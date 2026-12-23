"""Tests for pratyahara interval expansion (research tests T1-T10)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import pytest  # noqa: E402

from gaugegap.pratyahara import (  # noqa: E402
    FLAT,
    AmbiguousPratyahara,
    build_audit,
    compress_report,
    expand,
    expand_code,
    expand_unique,
)


def test_flat_list_shape():
    assert len(FLAT) == 43
    assert len(set(FLAT)) == 42  # ha occurs twice


def test_T1_aC_all_vowels():
    assert expand_code("aC") == ["a", "i", "u", "ṛ", "ḷ", "e", "o", "ai", "au"]


def test_T2_aK_simple_vowels_only():
    assert expand_code("aK") == ["a", "i", "u", "ṛ", "ḷ"]


def test_T3_aN_first_occurrence():
    assert expand("a", "Ṇ", marker_occurrence=1) == ["a", "i", "u"]


def test_T4_aN_second_occurrence_and_ambiguity_raises():
    out = expand("a", "Ṇ", marker_occurrence=2)
    assert len(out) == 14
    assert out[-1] == "la"
    with pytest.raises(AmbiguousPratyahara):
        expand("a", "Ṇ")
    with pytest.raises(AmbiguousPratyahara):
        expand_code("aṆ")


def test_T5_haL_all_consonants():
    tokens = expand_code("haL")
    assert len(tokens) == 34
    assert len(expand_unique("haL")) == 33  # second ha dropped


def test_T6_jhaS_retroflex_voiced_aspirates():
    assert expand_code("jhaṢ") == ["jha", "bha", "gha", "ḍha", "dha"]


def test_T7_jhaS_palatal_all_voiced_stops():
    assert len(expand_code("jhaŚ")) == 10


def test_T8_yaN_semivowels():
    assert expand("ya", "Ṇ", marker_occurrence=2) == ["ya", "va", "ra", "la"]


def test_T9_aL_entire_list():
    assert expand_code("aL") == FLAT
    assert len(expand_unique("aL")) == 42


def test_T10_invalid_inputs_raise():
    with pytest.raises(ValueError):
        expand("zz", "L")
    with pytest.raises(ValueError):
        expand("sa", "K")  # marker ends before the start


def test_compression_metrics_recomputed():
    assert compress_report("aC")["glyph_saving_pct"] == 81.8
    assert compress_report("haL")["glyph_saving_pct"] == 96.1
    assert compress_report("aL")["glyph_saving_pct"] == 97.7
    assert compress_report("jhaṢ")["glyph_saving_pct"] == 73.3
    assert compress_report("jhaṢ")["ratio"] == "5:1"


def test_glyph_saving_counts_the_code_in_glyphs_too():
    """haL is two symbols but three glyphs; counting it as two overstated the saving."""
    for code, glyphs in (("aC", 2), ("haL", 3), ("jhaṢ", 4)):
        report = compress_report(code)
        assert report["code_glyphs"] == glyphs
        written_out = sum(len(p) for p in expand_unique(code))
        assert report["glyph_saving_pct"] == round(100 * (1 - glyphs / written_out), 1)


def test_audit_passes_with_claim_boundary():
    audit = build_audit()
    assert audit["passed"] is True
    assert audit["an_ambiguity_raises"] is True
    assert "not a hash function" in audit["claim_boundary"]
