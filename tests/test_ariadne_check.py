"""Tests for the Ariadne finite audit (ariadne-0001).

Arithmetic tests pin the closed forms: the reported 13+10 split,
the (3+F)/3 ceiling on compression when coordinates stay raw, and
the car-style scenario that makes a 2.2x versus 25.4x gap
arithmetically consistent under stated assumptions. Synthetic
tests run the toy patch baseline and require it to beat scalar
quantization at the bracketing bitrates. The last test scans the
packet's own files with the Foundry's claim-boundary risk patterns
(as copied into the hadwiger-0001 tests) and requires zero matches.
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from gaugegap.ariadne_check import (  # noqa: E402
    CLAIM_BOUNDARY,
    build_audit,
    car_style_scenario,
    compression_ratio,
    coordinate_share,
    coordinates_raw_ceiling,
    encode_decode_patches,
    evaluate_kill_criteria,
    extract_patches,
    quantize_amplitude,
    raw_bits_per_patch,
    relative_l1,
    scalar_quantization_error,
    sdf_field,
    smooth_field,
    split_amplitude_pattern,
    token_budget,
    train_codebook,
)

# Risk patterns copied from the Foundry's claim-boundary audit.
RISK_PATTERNS = [
    ("millennium_solution", r"\b(solved|solution to|proof of)\s+(a\s+|the\s+)?(millennium|yang[- ]mills|navier[- ]stokes|riemann)\b"),
    ("named_problem_proof", r"\b((yang[- ]mills|navier[- ]stokes|riemann)\s+.*proof|proof\s+.*(yang[- ]mills|navier[- ]stokes|riemann))\b"),
    ("prize_claim", r"\b(clay prize|million[- ]dollar prize|\$1m|\$1 million)\b"),
    ("proof_complete", r"\b(proof complete|complete proof|fully proven|rigorous proof complete)\b"),
    ("publication_ready", r"\b(ready for publication|publication ready|publishable proof)\b"),
    ("certainty_overclaim", r"\b(proven|proved|guaranteed|cannot fail|definitive)\b"),
    ("ai_discovery_claim", r"\b(ai (discovered|proved|solved))\b"),
    ("quantum_proof_claim", r"\bquantum computer proves\b"),
]

AUDIT = build_audit()


def test_reported_split_and_vocabulary():
    b = token_budget()
    assert b["pattern_bits_reported"] + b["amplitude_bits_reported"] == 23
    assert b["pattern_vocabulary"] == 8192
    assert b["amplitude_levels"] == 1024
    assert b["joint_vocabulary"] == 8388608
    assert b["joint_vocabulary"] == (
        b["pattern_vocabulary"] * b["amplitude_levels"])


def test_raw_bits_closed_form():
    # 16 points, 3 coordinates + 4 fields, float32 each.
    assert raw_bits_per_patch(16, 4, 3) == 16 * 32 * 7 == 3584
    assert raw_bits_per_patch(1, 1, 3) == 128


def test_coordinate_share_and_ceiling():
    assert abs(coordinate_share(2) - 0.6) < 1e-12
    assert abs(coordinate_share(4) - 3 / 7) < 1e-12
    assert abs(coordinates_raw_ceiling(2) - 5 / 3) < 1e-12
    assert abs(coordinates_raw_ceiling(4) - 7 / 3) < 1e-12
    assert abs(coordinates_raw_ceiling(1) - 4 / 3) < 1e-12


def test_coordinates_raw_never_beats_ceiling():
    for fields in (1, 2, 4, 8):
        ceiling = coordinates_raw_ceiling(fields)
        for points in (1, 4, 16, 64, 256, 4096):
            ratio = compression_ratio(points, fields, 3,
                                      "coordinates_raw")
            assert ratio < ceiling
        # And it approaches the ceiling as patches grow.
        big = compression_ratio(100000, fields, 3,
                                "coordinates_raw")
        assert abs(big - ceiling) < 0.01


def test_geometry_mode_gap_at_car_patch_size():
    raw_mode = compression_ratio(16, 4, 3, "coordinates_raw")
    geo_mode = compression_ratio(16, 4, 3, "geometry_encoded")
    assert abs(raw_mode - 3584 / (16 * 96 + 92)) < 1e-12
    assert abs(geo_mode - 3584 / 92) < 1e-12
    assert geo_mode > 10 * raw_mode


def test_metadata_reduces_geometry_ratio_monotonically():
    ratios = [compression_ratio(16, 4, 3, "geometry_encoded", m)
              for m in (0, 32, 64, 128, 256)]
    assert ratios == sorted(ratios, reverse=True)
    assert ratios[0] > 38
    assert ratios[-1] < 11


def test_car_style_scenario_consistency():
    car = car_style_scenario()
    points = car["points_per_patch_at_2p2x_coordinates_raw"]
    assert 15.0 < points < 17.0
    # At that patch size the coordinates-raw ratio is 2.2 by
    # construction; check with the integer neighbour too.
    assert abs(compression_ratio(16, 4, 3, "coordinates_raw")
               - 2.2) < 0.02
    metadata = car["implied_metadata_bits_per_patch_at_25p4x"]
    assert 30.0 < metadata < 70.0
    # Feeding the implied metadata back lands near 25.4x.
    ratio = compression_ratio(16, 4, 3, "geometry_encoded",
                              round(metadata))
    assert abs(ratio - 25.4) < 1.0
    assert car["reported_ratios_status"] == "reported_not_checked"


def test_car_style_scenario_states_the_geometry_token():
    """The implied remainder has to pay for geometry before metadata."""
    car = car_style_scenario()
    with_token = car["if_geometry_takes_one_token_per_patch"]
    assert abs(with_token["ratio_geometry_encoded_at_16_points_no_metadata"]
               - 3584 / (5 * 23)) < 1e-3
    assert abs(car["implied_metadata_bits_per_patch_at_25p4x"]
               - with_token["implied_metadata_bits_per_patch_at_25p4x"]
               - 23) < 0.02


def test_fewer_fields_lower_ceiling():
    # One field against 3 coordinates: fields are a quarter of
    # the bytes, so tokenizing them alone caps at 1.33x.
    assert compression_ratio(128, 1, 3, "coordinates_raw") < 1.34
    assert compression_ratio(128, 1, 3, "geometry_encoded") > 100


def test_amplitude_pattern_split_roundtrip():
    vec = [0.5, -2.0, 1.0, 0.25]
    a, pattern = split_amplitude_pattern(vec)
    assert a == -2.0
    assert max(abs(p) for p in pattern) == 1.0
    assert [a * p for p in pattern] == vec
    a0, p0 = split_amplitude_pattern([0.0, 0.0])
    assert a0 == 0.0 and p0 == [0.0, 0.0]


def test_amplitude_quantizer_bounds_and_resolution():
    lo, hi = -2.0, 2.0
    for a in (-5.0, -2.0, -0.001, 0.0, 1.234, 2.0, 5.0):
        q = quantize_amplitude(a, lo, hi, 1024)
        assert lo <= q <= hi
    # 10-bit resolution over a range of 4: step under 0.004.
    q1 = quantize_amplitude(0.0, lo, hi, 1024)
    q2 = quantize_amplitude(0.01, lo, hi, 1024)
    assert 0 < q2 - q1 < 0.02


def test_sdf_zero_level_set_and_signs():
    sdf = sdf_field()
    flat = [v for row in sdf for v in row]
    assert min(flat) < 0 < max(flat)
    # Centre is inside the ellipse, corner outside.
    assert sdf[32][32] < 0
    assert sdf[0][0] > 0
    # Some grid points sit near the zero level set.
    assert min(abs(v) for v in flat) < 0.01


def test_patch_extraction_counts():
    patches = extract_patches(smooth_field(), 4)
    assert len(patches) == 256
    assert all(len(p) == 16 for p in patches)


def test_codebook_training_deterministic_and_bounded():
    patterns = [[math.sin(i + d) for d in range(16)]
                for i in range(200)]
    cb1 = train_codebook(patterns, size=8, iterations=3)
    cb2 = train_codebook(patterns, size=8, iterations=3)
    assert cb1 == cb2
    assert len(cb1) == 8
    decoded = encode_decode_patches(patterns[:10], cb1, -1.0, 1.0)
    assert len(decoded) == 10
    assert relative_l1(patterns[:10], decoded) < 1.0


def test_scalar_quantization_error_decreases_with_bits():
    field = smooth_field()
    e1 = scalar_quantization_error(field, 1)
    e2 = scalar_quantization_error(field, 2)
    e4 = scalar_quantization_error(field, 4)
    e8 = scalar_quantization_error(field, 8)
    assert e1 > e2 > e4 > e8
    assert e8 < 0.02


def test_toy_patch_beats_scalar_brackets():
    chans = AUDIT["synthetic_baseline"]["channels"]
    for name, c in chans.items():
        assert c["relative_l1_patch_token"] < 0.10, name
        assert (c["relative_l1_patch_token"]
                < c["relative_l1_scalar_2bit"]
                < c["relative_l1_scalar_1bit"]), name


def test_toy_bitrate_arithmetic():
    bitrate = AUDIT["synthetic_baseline"]["bitrate"]
    # 256 patches of 23 bits plus two float32 range values, per channel.
    per_channel = 256 * 23 + 2 * 32
    assert bitrate["total_token_bits"] == 256 * 2 * 23
    assert bitrate["total_bits"] == 2 * per_channel == 11904
    assert abs(bitrate["bits_per_point_per_channel"]
               - per_channel / 4096) < 1e-9
    assert bitrate["compression_vs_float32_fields_only"] == round(
        2 * 4096 * 32 / 11904, 2)
    # Scalar quantization needs the same range, so the bracket shifts with it.
    assert 1.0 < bitrate["bits_per_point_per_channel"] - 64 / 4096 < 2.0


def test_audit_passed_and_kill_criteria():
    assert AUDIT["passed"] is True
    assert all(c["passed"] for c in AUDIT["kill_criteria"])
    # Tampering with a recorded number flips a criterion.
    import copy
    bad = copy.deepcopy(AUDIT)
    bad["car_style_scenario"][
        "points_per_patch_at_2p2x_coordinates_raw"] = 500.0
    results = evaluate_kill_criteria(bad)
    assert not all(c["passed"] for c in results)


def test_reported_numbers_marked_not_checked():
    reported = AUDIT["paper"]["reported_not_checked"]
    assert "13 bits" in reported["token_split"]
    assert "25.4x" in reported["car_example"]
    assert "4.34" in reported["car_example"]
    assert AUDIT["not_checked"]
    assert "reported_not_checked" in CLAIM_BOUNDARY


def test_evidence_file_matches_fresh_run():
    evidence = json.loads(
        (ROOT / "evidence" / "ariadne-0001.audit.json").read_text())
    assert evidence["passed"] == AUDIT["passed"]
    assert evidence["token_budget"] == AUDIT["token_budget"]
    assert evidence["car_style_scenario"] == \
        AUDIT["car_style_scenario"]
    assert evidence["synthetic_baseline"] == \
        AUDIT["synthetic_baseline"]


def test_claim_boundary_scan_zero_matches():
    scanned = [
        ROOT / "hypotheses" / "ariadne-0001.yaml",
        ROOT / "docs" / "ariadne-claimcheck.md",
        ROOT / "evidence" / "ariadne-0001.audit.json",
    ]
    for path in scanned:
        text = path.read_text().lower()
        for name, pattern in RISK_PATTERNS:
            assert not re.search(pattern, text), (path, name)
