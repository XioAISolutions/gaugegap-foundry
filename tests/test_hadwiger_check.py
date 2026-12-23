"""Tests for the Hadwiger finite checker (hadwiger-0001).

Most tests exercise the checker itself on the four named bodies:
sampled points really lie on their bodies, the greedy cover uses at
most eight directions and leaves nothing uncovered, the cube corners
need eight directions in the candidate pool, and the shadow-boundary
proxy matches the two cases with known closed forms (sphere equator
2*pi, cube midpoint hexagon 6*sqrt(2)). The last test scans the
packet's own files with the Foundry's claim-boundary risk patterns
(scripts/claim_boundary_audit.py, as copied into the riemann-0001
tests) and requires zero matches.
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

from gaugegap.hadwiger_check import (  # noqa: E402
    CLAIM_BOUNDARY,
    ELLIPSOID_AXES,
    bodies,
    build_audit,
    candidate_directions,
    cube_body,
    cube_corner_lower_bound,
    ellipsoid_shadow_loop,
    evaluate_kill_criteria,
    greedy_cover,
    illuminates,
    loop_length,
    naive_two_plus_six,
    norm,
    polytope_shadow_loop,
    shortest_shadow,
    uncovered_count,
    unit,
)

# Risk patterns copied from the Foundry's scripts/claim_boundary_audit.py.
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

BODIES = bodies()
POOL = candidate_directions()


def test_four_named_bodies_present():
    assert set(BODIES) == {"cube", "sphere", "ellipsoid", "octahedron"}
    for body in BODIES.values():
        assert len(body["samples"]) > 100


def test_sample_normals_are_unit():
    for body in BODIES.values():
        for _point, normals in body["samples"]:
            assert normals
            for normal in normals:
                assert abs(norm(normal) - 1.0) < 1e-9


def test_sphere_samples_on_unit_sphere():
    for point, normals in BODIES["sphere"]["samples"]:
        assert abs(norm(point) - 1.0) < 1e-9
        assert normals[0] == point


def test_ellipsoid_samples_on_ellipsoid():
    a, b, c = ELLIPSOID_AXES
    for point, _normals in BODIES["ellipsoid"]["samples"]:
        value = (point[0] / a) ** 2 + (point[1] / b) ** 2 \
            + (point[2] / c) ** 2
        assert abs(value - 1.0) < 1e-9


def test_cube_samples_on_cube_surface():
    for point, _normals in BODIES["cube"]["samples"]:
        assert abs(max(abs(v) for v in point) - 1.0) < 1e-9
    corners = [s for s in BODIES["cube"]["samples"] if len(s[1]) == 3]
    assert len(corners) == 8


def test_illumination_rule_sign():
    # Direction pointing into the body at a face lights it; the
    # outward direction and a tangent direction do not.
    assert illuminates((-1.0, 0.0, 0.0), [(1.0, 0.0, 0.0)])
    assert not illuminates((1.0, 0.0, 0.0), [(1.0, 0.0, 0.0)])
    assert not illuminates((0.0, 1.0, 0.0), [(1.0, 0.0, 0.0)])
    # A corner needs every active normal satisfied at once.
    corner_normals = [(1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)]
    assert illuminates(unit((-1.0, -1.0, -1.0)), corner_normals)
    assert not illuminates(unit((-1.0, -1.0, 1.0)), corner_normals)


def test_greedy_cover_at_most_eight_each_body():
    for name, body in BODIES.items():
        chosen, uncovered = greedy_cover(body["samples"], POOL)
        assert uncovered == 0, name
        assert 1 <= len(chosen) <= 8, name
        assert uncovered_count(body["samples"], chosen) == 0, name


def test_cube_cover_uses_exactly_eight():
    chosen, uncovered = greedy_cover(BODIES["cube"]["samples"], POOL)
    assert uncovered == 0
    assert len(chosen) == 8


def test_removing_a_cube_direction_leaves_points_dark():
    chosen, _uncovered = greedy_cover(BODIES["cube"]["samples"], POOL)
    for k in range(len(chosen)):
        reduced = chosen[:k] + chosen[k + 1:]
        assert uncovered_count(BODIES["cube"]["samples"], reduced) > 0


def test_cube_corner_lower_bound_is_eight():
    lower = cube_corner_lower_bound(POOL)
    assert lower["corner_samples"] == 8
    assert lower["max_corners_per_candidate_direction"] == 1
    assert lower["directions_needed_at_least"] == 8


def test_greedy_cover_is_deterministic():
    first, _ = greedy_cover(BODIES["octahedron"]["samples"], POOL)
    second, _ = greedy_cover(BODIES["octahedron"]["samples"], POOL)
    assert first == second


def test_sphere_shadow_length_is_two_pi():
    loop = ellipsoid_shadow_loop((1.0, 1.0, 1.0), unit((1.0, 2.0, 3.0)))
    assert abs(loop_length(loop) - 2.0 * math.pi) < 1e-3


def test_cube_shadow_hexagon_is_six_sqrt_two():
    loop = polytope_shadow_loop(cube_body(), unit((1.0, 1.0, 1.0)))
    assert len(loop) == 6
    assert abs(loop_length(loop) - 6.0 * math.sqrt(2.0)) < 1e-9


def test_shadow_proxy_under_twelve_six_arcs_under_two():
    for name, body in BODIES.items():
        shadow = shortest_shadow(body)
        assert shadow["length_proxy"] < 12.0, name
        assert len(shadow["six_arc_lengths"]) == 6, name
        assert max(shadow["six_arc_lengths"]) < 2.0, name
        assert abs(norm(shadow["_axis_vec"]) - 1.0) < 1e-9, name


def test_naive_two_plus_six_reported_as_found():
    for name, body in BODIES.items():
        result = naive_two_plus_six(body, shortest_shadow(body))
        assert result["directions"] == 8, name
        assert 0 <= result["uncovered_sampled_points"] \
            <= result["sampled_points"], name
    # The crude sketch is not the paper's construction: on the cube
    # it leaves sampled points dark, and that is recorded.
    cube_result = naive_two_plus_six(
        BODIES["cube"], shortest_shadow(BODIES["cube"]))
    assert cube_result["uncovered_sampled_points"] > 0


def test_audit_passes_and_states_its_limits():
    audit = build_audit()
    assert audit["passed"] is True
    assert audit["kill_criteria_triggered"] == []
    assert audit["claim_boundary"] == CLAIM_BOUNDARY
    assert audit["not_checked"]
    assert set(audit["bodies"]) == set(BODIES)
    for result in audit["bodies"].values():
        assert result["greedy_directions_used"] <= 8
        assert result["greedy_uncovered"] == 0


def test_kill_criteria_fire_on_tampered_audit():
    audit = build_audit()
    audit["bodies"]["cube"]["greedy_directions_used"] = 9
    audit["bodies"]["sphere"]["greedy_uncovered"] = 3
    triggered = evaluate_kill_criteria(audit)
    assert "cube_needed_more_than_eight_directions" in triggered
    assert "sphere_sampled_points_left_uncovered" in triggered


def test_evidence_file_matches_a_fresh_run():
    evidence = json.loads(
        (ROOT / "evidence" / "hadwiger-0001.audit.json").read_text())
    fresh = build_audit()
    assert evidence["passed"] is True
    assert evidence["schema"] == fresh["schema"]
    for name in BODIES:
        assert evidence["bodies"][name]["greedy_directions_used"] \
            == fresh["bodies"][name]["greedy_directions_used"]
        assert evidence["bodies"][name]["shadow_boundary"][
            "length_proxy"] == fresh["bodies"][name][
            "shadow_boundary"]["length_proxy"]


def test_packet_files_pass_claim_boundary_scan():
    scanned = [
        ROOT / "hypotheses" / "hadwiger-0001.yaml",
        ROOT / "docs" / "hadwiger-claimcheck.md",
        ROOT / "evidence" / "hadwiger-0001.audit.json",
    ]
    for path in scanned:
        text = path.read_text()
        for label, pattern in RISK_PATTERNS:
            assert not re.search(pattern, text, re.IGNORECASE), \
                f"{label} matched in {path.name}"
