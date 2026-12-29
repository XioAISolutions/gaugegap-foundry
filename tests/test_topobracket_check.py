"""Tests for the topology-optimized bracket audit
(topobracket-0001).

Arithmetic tests pin the reel ratios and strength-to-weight.
FEM tests check the pure-Python Q4 solver against the
Euler-Bernoulli cantilever closed form. SIMP tests require
compliance to improve over iterations at held volume fraction
and to beat the equal-mass flat, lattice and rib-like baselines.
Derating and buckling tests pin the scenario arithmetic and its
monotonicity. The last test scans the packet's own files with
the Foundry's claim-boundary risk patterns (as copied into the
ariadne-0001 tests) and requires zero matches.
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

from gaugegap.topobracket_check import (  # noqa: E402
    CLAIM_BOUNDARY,
    Cantilever,
    analytic_cantilever_check,
    baseline_densities,
    buckling_sanity,
    build_audit,
    derating_scenarios,
    evaluate_kill_criteria,
    plate_buckling_stress_mpa,
    reel_ratios,
    simp_optimize,
    solve,
    strength_to_weight,
    toy_comparison,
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


def test_reel_ratios_closed_form():
    r = reel_ratios()
    assert abs(r["ai_vs_flat"] - 1610.0 / 88.0) < 1e-12
    assert abs(r["ai_vs_flat"] - 18.295) < 0.001
    assert abs(r["ai_vs_lattice"] - 1610.0 / 255.0) < 1e-12
    assert abs(r["ai_vs_classic_rib"] - 1610.0 / 737.0) < 1e-12
    assert abs(r["ai_vs_classic_rib"] - 2.185) < 0.001
    assert r["ordering_flat_lt_lattice_lt_rib_lt_ai"] is True


def test_strength_to_weight_closed_form():
    s = strength_to_weight()
    ai = s["ai_topology_optimized"]
    assert abs(ai["kg_per_gram"] - 1610.0 / 317.0) < 1e-12
    assert abs(ai["times_own_weight"] - 1610.0 / 0.317) < 1e-9
    assert abs(s["flat"]["kg_per_gram"] - 88.0 / 317.0) < 1e-12


def test_fem_matches_euler_bernoulli_within_tolerance():
    check = analytic_cantilever_check()
    # Closed form: P L^3 / (3 E I), L=30, I=6^3/12=18, P=E=1.
    assert abs(check["euler_bernoulli_tip_deflection"]
               - 30.0 ** 3 / (3.0 * 18.0)) < 1e-9
    assert abs(check["ratio_fem_over_eb"] - 1.0) < 0.10


def test_fem_solid_block_stiffer_than_voided():
    mesh = Cantilever(12, 6)
    _u, solid, _cg = solve(mesh, [1.0] * 72)
    _u, half, _cg = solve(mesh, [0.5] * 72)
    # Uniform density 0.5 with penalization 3 scales stiffness
    # by 0.125, so compliance scales by 8 (up to emin).
    assert abs(half / solid - 8.0) < 0.01


def test_baselines_equal_mass():
    for name, dens in baseline_densities(24, 12, 0.4).items():
        assert abs(sum(dens) / len(dens) - 0.4) < 0.01, name
        assert min(dens) >= 0.001 and max(dens) <= 1.0


def test_simp_improves_and_beats_baselines():
    toy = AUDIT["toy_simp"]
    history = toy["simp_compliance_history"]
    assert len(history) == toy["iterations"] + 1
    assert history[-1] < history[0] / 3.0
    assert all(history[i + 1] <= history[i] * 1.02
               for i in range(len(history) - 1))
    assert abs(toy["simp_volume_fraction_actual"] - 0.4) < 0.01
    for name in ("flat_strip", "lattice_grid", "rib_like",
                 "uniform_density"):
        assert (toy["simp_final_compliance"]
                < toy["baselines"][name]["compliance"]), name
    ratios = toy["stiffness_ratio_vs_baseline"]
    assert ratios["flat_strip"] > 4.0
    assert ratios["lattice_grid"] > 2.0
    assert ratios["rib_like"] > 2.0


def test_simp_small_grid_smoke():
    result = simp_optimize(nx=12, ny=6, volume_fraction=0.5,
                           iterations=5)
    assert result["compliance_history"][-1] \
        < result["compliance_history"][0]
    assert abs(result["volume_fraction_actual"] - 0.5) < 0.01


def test_derating_closed_form_and_monotonic():
    d = derating_scenarios(1610.0)
    best = d["best_case_print"]
    assert abs(best["combined_factor"] - 0.90 * 1.00 * 0.85) < 1e-12
    assert abs(best["derated_load_kg"]
               - 1610.0 * best["combined_factor"]) < 1e-9
    loads = [d[k]["derated_load_kg"] for k in
             ("best_case_print", "typical_print", "poor_print")]
    assert loads == sorted(loads, reverse=True)
    assert d["range_kg"] == [min(loads), max(loads)]
    assert d["range_kg"][1] < 1610.0
    # Scaling the input scales every scenario linearly.
    d2 = derating_scenarios(3220.0)
    assert abs(d2["range_kg"][1] - 2.0 * d["range_kg"][1]) < 1e-9


def test_plate_buckling_closed_form_and_monotonic():
    sigma = plate_buckling_stress_mpa(3.0, 60.0)
    expected = (4.0 * math.pi ** 2 * 3400.0
                / (12.0 * (1.0 - 0.35 ** 2)) * (3.0 / 60.0) ** 2)
    assert abs(sigma - expected) < 1e-9
    assert sigma < 50.0
    # Thicker rib buckles later; wider rib buckles earlier.
    assert plate_buckling_stress_mpa(4.0, 60.0) > sigma
    assert plate_buckling_stress_mpa(3.0, 40.0) > sigma
    # Quadratic in thickness: doubling t quadruples sigma_cr.
    assert abs(plate_buckling_stress_mpa(6.0, 60.0) / sigma
               - 4.0) < 1e-9
    sanity = buckling_sanity()
    assert 0.05 < sanity["thickness_over_width_at_50mpa"] < 0.08


def test_audit_passed_and_evidence_matches():
    assert AUDIT["passed"] is True
    assert all(c["passed"] for c in evaluate_kill_criteria(AUDIT))
    assert AUDIT["reel_numbers_status"] == "reported_not_checked"
    evidence_path = ROOT / "evidence" / "topobracket-0001.audit.json"
    evidence = json.loads(evidence_path.read_text())
    for key in ("reel_arithmetic", "toy_simp", "derating",
                "buckling", "passed"):
        assert evidence[key] == AUDIT[key], key


def test_claim_boundary_scan():
    files = [
        ROOT / "hypotheses" / "topobracket-0001.yaml",
        ROOT / "src" / "gaugegap" / "topobracket_check.py",
        ROOT / "docs" / "topobracket-claimcheck.md",
        ROOT / "evidence" / "topobracket-0001.audit.json",
    ]
    for path in files:
        text = path.read_text().lower()
        for name, pattern in RISK_PATTERNS:
            assert not re.search(pattern, text), (path.name, name)
    assert "reported_not_checked" in CLAIM_BOUNDARY
