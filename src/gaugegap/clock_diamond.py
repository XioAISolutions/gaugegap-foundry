"""Finite geometry audit of a 12-hour clock diamond over a tesseract sketch.

The source figure (Robert Edward Grant, Instagram carousel Dfa0yx2jUUl,
slide 6) stacks two drawings: a wireframe cube/tesseract with toroidal
loops on top, and a square frame holding a rotated square (diamond) with
an inscribed 12-hour clock and a dense radial chord web below. This module
rebuilds only the finite geometry of that lower/upper figure as exact,
deterministic coordinates and audits it.

The registered observable is a symmetry gap: the clock points alone are
invariant under 30-degree rotation (12-fold), but the combined figure
(clock + diamond + square frame) is invariant only under 90-degree
rotation (4-fold). The audit also counts the chord web exactly, including
the trap that the six diameters are concurrent at the centre, so the
naive C(12, 4) interior-intersection count overcounts distinct points.

CLAIM BOUNDARY
--------------
Finite geometry of a drawn figure only. This is not a quantum clock, not
a theory of time, and not evidence for the Emerald Tablets, "Master of
Time", or any metaphysical claim in the source post's caption. The
tesseract and torus objects are the standard mathematical objects the
drawing depicts, audited as finite coordinate sets.
"""
from __future__ import annotations

import itertools
import json
import math
from typing import Iterable, Sequence

Point = tuple[float, float]

CLAIM_BOUNDARY = (
    "Finite geometry of a drawn figure only; not a quantum clock, not a "
    "theory of time, and not evidence for the Emerald Tablets or any "
    "metaphysical claim in the source caption."
)

TOL = 1e-9


def hour_points() -> list[Point]:
    """The 12 clock positions on the unit circle, 12 at the top."""
    return [
        (math.sin(math.radians(30 * k)), math.cos(math.radians(30 * k)))
        for k in range(12)
    ]


def diamond_vertices() -> list[Point]:
    """Diamond (rotated square) vertices: the 12, 3, 6 and 9 positions."""
    pts = hour_points()
    return [pts[0], pts[3], pts[6], pts[9]]


def square_corners() -> list[Point]:
    return [(-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0)]


def combined_figure_points() -> list[Point]:
    """Clock points plus the square frame corners (the full lower figure)."""
    return hour_points() + square_corners()


def _rotate(p: Point, angle_deg: float) -> Point:
    a = math.radians(angle_deg)
    c, s = math.cos(a), math.sin(a)
    return (c * p[0] - s * p[1], s * p[0] + c * p[1])


def symmetry_residual(points: Sequence[Point], angle_deg: float) -> float:
    """Max over rotated points of the distance to the nearest original point.

    Zero (to tolerance) iff the point set is invariant under the rotation.
    """
    worst = 0.0
    for p in points:
        r = _rotate(p, angle_deg)
        d = min(math.hypot(r[0] - q[0], r[1] - q[1]) for q in points)
        worst = max(worst, d)
    return worst


def chord_pairs() -> list[tuple[int, int]]:
    """All unordered hour-point pairs: the full chord web K12."""
    return list(itertools.combinations(range(12), 2))


def _segment_intersection(
    a: Point, b: Point, c: Point, d: Point
) -> Point | None:
    """Interior intersection point of segments ab and cd, or None."""
    r = (b[0] - a[0], b[1] - a[1])
    s = (d[0] - c[0], d[1] - c[1])
    denom = r[0] * s[1] - r[1] * s[0]
    if abs(denom) < 1e-12:
        return None
    t = ((c[0] - a[0]) * s[1] - (c[1] - a[1]) * s[0]) / denom
    u = ((c[0] - a[0]) * r[1] - (c[1] - a[1]) * r[0]) / denom
    if 1e-9 < t < 1 - 1e-9 and 1e-9 < u < 1 - 1e-9:
        return (a[0] + t * r[0], a[1] + t * r[1])
    return None


def chord_intersection_audit() -> dict:
    """Count crossing chord pairs and distinct interior intersection points.

    Every 4-subset of hour points contributes exactly one crossing pair,
    so crossing_pairs == C(12, 4) == 495. Distinct points are fewer: the
    six diameters all pass through the centre, collapsing C(6, 2) == 15
    crossing pairs onto one point, and any further concurrencies in the
    regular 12-gon arrangement are found by coordinate clustering, not
    assumed.
    """
    pts = hour_points()
    pairs = chord_pairs()
    crossing_pairs = 0
    clusters: dict[tuple[float, float], int] = {}
    for (i, j), (k, l) in itertools.combinations(pairs, 2):
        if len({i, j, k, l}) < 4:
            continue
        hit = _segment_intersection(pts[i], pts[j], pts[k], pts[l])
        if hit is None:
            continue
        crossing_pairs += 1
        key = (round(hit[0], 6), round(hit[1], 6))
        clusters[key] = clusters.get(key, 0) + 1
    centre_multiplicity = clusters.get((0.0, 0.0), 0)
    return {
        "chords": len(pairs),
        "crossing_pairs": crossing_pairs,
        "distinct_interior_points": len(clusters),
        "centre_crossing_pairs": centre_multiplicity,
        "max_multiplicity": max(clusters.values()) if clusters else 0,
    }


def tesseract_vertices() -> list[tuple[int, int, int, int]]:
    return list(itertools.product((-1, 1), repeat=4))


def tesseract_edges() -> list[tuple[int, int]]:
    verts = tesseract_vertices()
    edges = []
    for i, v in enumerate(verts):
        for j, w in enumerate(verts):
            if j > i and sum(1 for a, b in zip(v, w) if a != b) == 1:
                edges.append((i, j))
    return edges


def tesseract_projection() -> list[Point]:
    """Deterministic 4D -> 2D projection: w-scale, then an oblique z-shift."""
    out: list[Point] = []
    for x, y, z, w in tesseract_vertices():
        s = 0.6 + 0.4 * ((w + 1) / 2)  # inner cube 0.6, outer cube 1.0
        out.append((x * s + 0.35 * z * s, y * s + 0.25 * z * s))
    return out


def torus_loop_points(
    centre: Point, radius: float, n: int = 64
) -> list[Point]:
    """Sample points of one vertical circular loop from the upper drawing."""
    return [
        (
            centre[0] + radius * math.cos(2 * math.pi * k / n),
            centre[1] + radius * math.sin(2 * math.pi * k / n),
        )
        for k in range(n)
    ]


def build_audit() -> dict:
    clock30 = symmetry_residual(hour_points(), 30.0)
    clock90 = symmetry_residual(hour_points(), 90.0)
    comb30 = symmetry_residual(combined_figure_points(), 30.0)
    comb90 = symmetry_residual(combined_figure_points(), 90.0)
    chords = chord_intersection_audit()
    proj = tesseract_projection()
    passed = (
        clock30 < 1e-9
        and clock90 < 1e-9
        and comb90 < 1e-9
        and comb30 > 0.1
        and chords["crossing_pairs"] == 495
        and chords["centre_crossing_pairs"] == 15
        and len(tesseract_vertices()) == 16
        and len(tesseract_edges()) == 32
        and len(set((round(x, 9), round(y, 9)) for x, y in proj)) == 16
    )
    return {
        "schema": "gaugegap.clock_diamond_audit.v1",
        "source": "Instagram carousel Dfa0yx2jUUl slide 6 (Grant), geometry only",
        "clock_symmetry_residual_30deg": clock30,
        "clock_symmetry_residual_90deg": clock90,
        "combined_symmetry_residual_30deg": comb30,
        "combined_symmetry_residual_90deg": comb90,
        "symmetry_gap": "D12_clock_to_D4_combined",
        "chord_audit": chords,
        "tesseract": {
            "vertices": len(tesseract_vertices()),
            "edges": len(tesseract_edges()),
            "projected_points_distinct": len(
                set((round(x, 9), round(y, 9)) for x, y in proj)
            ),
        },
        "passed": passed,
        "claim_boundary": CLAIM_BOUNDARY,
    }


if __name__ == "__main__":
    print(json.dumps(build_audit(), indent=2))
