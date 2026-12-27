"""Tests for the Jacobian counterexample exact check
(jacobian-0001).

Exact-arithmetic tests pin the determinant identity, the
three-point collision, the determinant-one normalization,
identity padding, and the cubic fiber identity. A tamper test
perturbs one coefficient and requires the determinant to stop
being constant. The last test scans the packet's own files with
the Foundry's claim-boundary risk patterns (as copied into the
ariadne-0001 tests) and requires zero matches.
"""
from __future__ import annotations

import json
import re
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from gaugegap.jacobian_check import (  # noqa: E402
    CLAIM_BOUNDARY,
    COLLISION_IMAGE,
    COLLISION_POINTS,
    Poly,
    alpoge_map,
    build_audit,
    cubic_fiber_identity,
    determinant,
    evaluate_map,
    jacobian_matrix,
    random_point_crosscheck,
    tamper_check,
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


def test_map_degrees_and_terms():
    components = alpoge_map(3)
    assert [c.total_degree() for c in components] == [7, 6, 4]
    assert [len(c.terms) for c in components] == [7, 6, 3]


def test_determinant_identically_minus_two():
    det = determinant(jacobian_matrix(alpoge_map(3)))
    assert det.is_constant(-2)
    assert det.terms == {(0, 0, 0): Fraction(-2)}


def test_collision_exact():
    components = alpoge_map(3)
    images = [evaluate_map(components, pt)
              for pt in COLLISION_POINTS]
    assert images == [COLLISION_IMAGE] * 3
    assert len(set(COLLISION_POINTS)) == 3


def test_normalized_map_determinant_one():
    components = alpoge_map(3)
    normalized = [components[0] * Fraction(-1, 2),
                  components[1], components[2]]
    det = determinant(jacobian_matrix(normalized))
    assert det.is_constant(1)
    images = [evaluate_map(normalized, pt)
              for pt in COLLISION_POINTS]
    assert images == [(Fraction(1, 8), Fraction(0),
                       Fraction(0))] * 3


def test_identity_padding():
    for n in (4, 5):
        padded = alpoge_map(n)
        det = determinant(jacobian_matrix(padded))
        assert det.is_constant(-2)
        pts = [pt + (Fraction(7),) * (n - 3)
               for pt in COLLISION_POINTS]
        images = [evaluate_map(padded, pt) for pt in pts]
        assert len(set(images)) == 1
        assert images[0][:3] == COLLISION_IMAGE


def test_cubic_fiber_identity():
    result = cubic_fiber_identity()
    assert result["identity_is_zero_polynomial"]
    assert result["a_at_collision_target"] == "-4"
    assert result["collision_x_coordinates"] == ["0", "1", "-1"]


def test_tamper_breaks_constancy():
    result = tamper_check()
    assert not result["determinant_still_constant"]
    # Also tamper a different component/coefficient directly.
    components = alpoge_map(3)
    x = Poly.var(3, 0)
    tampered = list(components)
    tampered[2] = components[2] + x ** 2
    det = determinant(jacobian_matrix(tampered))
    assert not det.is_constant()


def test_random_rational_crosscheck():
    result = random_point_crosscheck(trials=100)
    assert result["all_minus_two"]


def test_poly_arithmetic_basics():
    x, y = Poly.var(2, 0), Poly.var(2, 1)
    assert (x + y) ** 2 == x ** 2 + 2 * x * y + y ** 2
    assert ((x ** 3).deriv(0)).evaluate(
        (Fraction(2), Fraction(5))) == 12
    assert (x * y).evaluate((Fraction(1, 2),
                             Fraction(2, 3))) == Fraction(1, 3)


def test_audit_passed_and_evidence_matches():
    assert AUDIT["passed"]
    assert all(c["passed"] for c in AUDIT["kill_criteria"])
    evidence = json.loads(
        (ROOT / "evidence" / "jacobian-0001.audit.json")
        .read_text())
    for key in ("jacobian_determinant", "collision",
                "normalized_map", "identity_padding",
                "cubic_fiber", "passed"):
        assert evidence[key] == AUDIT[key], key


def test_claim_boundary_scan():
    files = [
        ROOT / "hypotheses" / "jacobian-0001.yaml",
        ROOT / "src" / "gaugegap" / "jacobian_check.py",
        ROOT / "docs" / "jacobian-claimcheck.md",
        ROOT / "evidence" / "jacobian-0001.audit.json",
    ]
    for path in files:
        text = path.read_text().lower()
        for name, pattern in RISK_PATTERNS:
            assert not re.search(pattern, text), (path, name)
    assert "two-dimensional" in CLAIM_BOUNDARY
