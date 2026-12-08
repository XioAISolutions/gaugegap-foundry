"""Tests for the clock-diamond finite geometry audit."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from gaugegap.clock_diamond import (  # noqa: E402
    build_audit,
    chord_intersection_audit,
    combined_figure_points,
    diamond_vertices,
    hour_points,
    symmetry_residual,
    tesseract_edges,
    tesseract_projection,
    tesseract_vertices,
    torus_loop_points,
)


def test_hour_points_on_unit_circle():
    pts = hour_points()
    assert len(pts) == 12
    for x, y in pts:
        assert abs(x * x + y * y - 1.0) < 1e-12
    assert pts[0] == (0.0, 1.0)  # 12 at the top


def test_diamond_vertices_are_cardinal_hours():
    pts = hour_points()
    assert diamond_vertices() == [pts[0], pts[3], pts[6], pts[9]]


def test_clock_alone_is_12_fold_symmetric():
    assert symmetry_residual(hour_points(), 30.0) < 1e-9
    assert symmetry_residual(hour_points(), 90.0) < 1e-9


def test_combined_figure_breaks_to_4_fold():
    assert symmetry_residual(combined_figure_points(), 90.0) < 1e-9
    assert symmetry_residual(combined_figure_points(), 30.0) > 0.1


def test_chord_web_counts():
    audit = chord_intersection_audit()
    assert audit["chords"] == 66
    assert audit["crossing_pairs"] == 495  # C(12, 4)
    # The 6 diameters are concurrent: 15 crossing pairs land on the centre,
    # so distinct points must be strictly below the naive 495.
    assert audit["centre_crossing_pairs"] == 15
    # Many further concurrencies in the regular 12-gon arrangement collapse
    # the distinct point count to exactly 301.
    assert audit["distinct_interior_points"] == 301


def test_tesseract_counts_and_projection():
    assert len(tesseract_vertices()) == 16
    assert len(tesseract_edges()) == 32
    proj = tesseract_projection()
    assert len({(round(x, 9), round(y, 9)) for x, y in proj}) == 16


def test_torus_loop_points_on_circle():
    pts = torus_loop_points((0.5, 0.5), 0.25, n=32)
    for x, y in pts:
        assert abs((x - 0.5) ** 2 + (y - 0.5) ** 2 - 0.25**2) < 1e-9


def test_audit_passes_with_claim_boundary():
    audit = build_audit()
    assert audit["passed"] is True
    assert audit["symmetry_gap"] == "D12_clock_to_D4_combined"
    assert "not a quantum clock" in audit["claim_boundary"]
