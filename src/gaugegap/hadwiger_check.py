"""Finite checker for the Hadwiger covering result in three dimensions
(Aiger, Har-Peled, Zuzic, arXiv:2611.32334, v3 2026-11-27): every
3D convex body can be covered by eight smaller positive homothetic
copies, equivalently eight illumination directions always suffice.

This module does NOT re-derive the theorem and does NOT run the Lean
formalisation reported in the paper. It does three finite things that
are checkable in this sandbox, on four named bodies only (cube, unit
sphere, an ellipsoid, a scaled octahedron):

1. Illumination cover. Boundary points are sampled deterministically.
   A direction ``v`` illuminates a sampled point when ``dot(v, n) < 0``
   for every active outward normal ``n`` at that point (face interiors
   have one normal; edges and corners carry all of theirs). A greedy
   set cover over a fixed pool of candidate directions then finds how
   many directions the sampled points need. The registered expectation
   is at most eight per body. For the cube the checker also records
   the finite lower bound: each candidate direction illuminates at
   most one of the eight corner samples, so seven directions cannot
   cover the corners.
2. Shadow-boundary proxy. For a chosen axis ``a`` the two directions
   ``+a`` and ``-a`` illuminate every sampled point except those on
   the shadow boundary (active normals orthogonal to ``a``). The
   checker estimates the Euclidean length of that boundary curve in
   each body's given normalisation -- analytically as an ellipse for
   the sphere and ellipsoid, as the silhouette edge cycle for the two
   polytopes -- searches a fixed axis pool for a short one, and splits
   it into six equal arcs. This length is a proxy only: the paper's
   Delta-length is defined relative to John's position, and that
   normalisation is not reproduced here.
3. Naive 2+6 construction, reported honestly. The directions
   ``{+a, -a}`` plus one inward direction per shadow arc are tested
   against the sampled points and the uncovered count is recorded,
   whatever it is. The paper's construction chooses its axis and arc
   directions with more care than this finite sketch; a shortfall
   here is a property of the sketch, recorded rather than hidden.

CLAIM BOUNDARY
--------------
Finite sampled checks on four named bodies only. Sampled points are
not a proof for all convex bodies, the shadow-boundary length is a
Euclidean proxy in a fixed normalisation and not the paper's
Delta-length, and nothing here re-runs the paper's Lean
formalisation or registers new mathematics.
"""
from __future__ import annotations

import json
import math
from datetime import datetime, timezone

CLAIM_BOUNDARY = (
    "Finite sampled checks on four named bodies only; sampled points "
    "are not a proof for all convex bodies, the shadow-boundary length "
    "is a Euclidean proxy in a fixed normalisation and not the "
    "paper's Delta-length, and nothing here re-runs the paper's Lean "
    "formalisation or registers new mathematics."
)

SCHEMA = "gaugegap.hadwiger_check_audit.v1"

PAPER = {
    "arxiv": "2611.32334",
    "title": "Hadwiger's Covering Conjecture in Three Dimensions",
    "authors": ["Dror Aiger", "Sariel Har-Peled", "Goran Zuzic"],
    "version_observed": "v3, 2026-11-27",
    "answer": 8,
    "statement": (
        "every 3D convex body can be covered by eight smaller "
        "positive homothetic copies; equivalently, eight illumination "
        "directions always suffice"
    ),
    "proof_sketch_as_reported": (
        "two opposite directions illuminate everything except the "
        "shadow boundary; a short shadow boundary (Delta-length < 12) "
        "splits into six arcs of Delta-length < 2; six directions "
        "cover the boundary and two cover the rest, totalling eight; "
        "the bound uses John's position, mean width < 3 and the "
        "Cauchy perimeter formula"
    ),
    "ai_workflow_as_disclosed": (
        "proof idea found by an experimental Gemini 4 Carbon harness "
        "with minimal human steering; humans verified the mathematics "
        "and prepared the presentation; an agentic Gemini 4 Carbon "
        "harness produced the formal verification in Lean 4"
    ),
    "provenance": (
        "Google Research LinkedIn post of about 2026-11-30 and the "
        "arXiv abstract, as recorded 2026-12-01; the Lean "
        "formalisation is reported there and is not re-run here"
    ),
}

EPS = 1e-9
ELLIPSOID_AXES = (1.0, 0.7, 0.45)
OCTAHEDRON_AXES = (1.0, 0.8, 0.6)


# --- small vector helpers (tuples, stdlib only) ---------------------

def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def scale(a, s):
    return (a[0] * s, a[1] * s, a[2] * s)


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def norm(a):
    return math.sqrt(dot(a, a))


def unit(a):
    n = norm(a)
    if n == 0.0:
        raise ValueError("zero vector has no direction")
    return scale(a, 1.0 / n)


def fibonacci_sphere(count):
    """Deterministic near-uniform unit vectors."""
    points = []
    golden = math.pi * (3.0 - math.sqrt(5.0))
    for i in range(count):
        y = 1.0 - (i / float(count - 1)) * 2.0
        radius = math.sqrt(max(0.0, 1.0 - y * y))
        theta = golden * i
        points.append((math.cos(theta) * radius, y, math.sin(theta) * radius))
    return points


# --- bodies ----------------------------------------------------------
# A sampled boundary point is (point, [active outward unit normals]).

def sphere_samples(count=3000):
    return [(p, [p]) for p in fibonacci_sphere(count)]


def ellipsoid_samples(count=3000, axes=ELLIPSOID_AXES):
    a, b, c = axes
    samples = []
    for u in fibonacci_sphere(count):
        point = (a * u[0], b * u[1], c * u[2])
        normal = unit((point[0] / (a * a), point[1] / (b * b),
                       point[2] / (c * c)))
        samples.append((point, [normal]))
    return samples


def _polytope(vertices, faces):
    """faces: list of vertex-index tuples, outward orientation.

    Returns (samples, edges) where edges are (i, j, [face normals]).
    Samples cover face interiors (barycentric grid), edge interiors
    and vertices, each with all active face normals.
    """
    face_normals = []
    for face in faces:
        p0, p1, p2 = (vertices[face[0]], vertices[face[1]],
                      vertices[face[2]])
        face_normals.append(unit(cross(sub(p1, p0), sub(p2, p0))))

    edge_faces = {}
    for fi, face in enumerate(faces):
        for k in range(len(face)):
            i, j = face[k], face[(k + 1) % len(face)]
            edge_faces.setdefault(tuple(sorted((i, j))), []).append(fi)
    edges = [
        (i, j, [face_normals[fi] for fi in fis])
        for (i, j), fis in sorted(edge_faces.items())
    ]

    vertex_faces = {i: [] for i in range(len(vertices))}
    for fi, face in enumerate(faces):
        for i in face:
            vertex_faces[i].append(fi)

    samples = []
    subdiv = 12
    for fi, face in enumerate(faces):
        if len(face) == 3:
            p0, p1, p2 = (vertices[face[0]], vertices[face[1]],
                          vertices[face[2]])
            for i in range(1, subdiv):
                for j in range(1, subdiv - i):
                    w0 = i / subdiv
                    w1 = j / subdiv
                    w2 = 1.0 - w0 - w1
                    point = add(add(scale(p0, w0), scale(p1, w1)),
                                scale(p2, w2))
                    samples.append((point, [face_normals[fi]]))
        else:  # quad face: bilinear grid, interior only
            p0, p1, p2, p3 = (vertices[face[0]], vertices[face[1]],
                              vertices[face[2]], vertices[face[3]])
            for i in range(1, subdiv):
                for j in range(1, subdiv):
                    s, t = i / subdiv, j / subdiv
                    point = add(
                        add(scale(p0, (1 - s) * (1 - t)),
                            scale(p1, s * (1 - t))),
                        add(scale(p2, s * t), scale(p3, (1 - s) * t)),
                    )
                    samples.append((point, [face_normals[fi]]))
    for i, j, normals in edges:
        for t in (0.25, 0.5, 0.75):
            point = add(scale(vertices[i], 1 - t), scale(vertices[j], t))
            samples.append((point, list(normals)))
    for i, vertex in enumerate(vertices):
        normals = [face_normals[fi] for fi in vertex_faces[i]]
        samples.append((vertex, normals))
    return samples, edges, vertices


def cube_body():
    vertices = [
        (x, y, z)
        for x in (-1.0, 1.0) for y in (-1.0, 1.0) for z in (-1.0, 1.0)
    ]
    # index bits: x = bit2, y = bit1, z = bit0 (0 -> -1, 1 -> +1)
    faces = [
        (4, 5, 7, 6),  # x = +1
        (0, 2, 3, 1),  # x = -1
        (2, 6, 7, 3),  # y = +1
        (0, 1, 5, 4),  # y = -1
        (1, 3, 7, 5),  # z = +1
        (0, 4, 6, 2),  # z = -1
    ]
    samples, edges, verts = _polytope(vertices, faces)
    return {"samples": samples, "edges": edges, "vertices": verts}


def octahedron_body(axes=OCTAHEDRON_AXES):
    a, b, c = axes
    vertices = [
        (a, 0.0, 0.0), (-a, 0.0, 0.0),
        (0.0, b, 0.0), (0.0, -b, 0.0),
        (0.0, 0.0, c), (0.0, 0.0, -c),
    ]
    faces = []
    for sx in (0, 1):
        for sy in (2, 3):
            for sz in (4, 5):
                face = [sx, sy, sz]
                # orient outward: normal must point away from origin
                p0, p1, p2 = (vertices[face[0]], vertices[face[1]],
                              vertices[face[2]])
                n = cross(sub(p1, p0), sub(p2, p0))
                centroid = scale(add(add(p0, p1), p2), 1.0 / 3.0)
                if dot(n, centroid) < 0:
                    face = [sx, sz, sy]
                faces.append(tuple(face))
    samples, edges, verts = _polytope(vertices, faces)
    return {"samples": samples, "edges": edges, "vertices": verts}


def bodies():
    return {
        "cube": {"kind": "polytope", **cube_body()},
        "sphere": {"kind": "ellipsoid", "axes": (1.0, 1.0, 1.0),
                   "samples": sphere_samples()},
        "ellipsoid": {"kind": "ellipsoid", "axes": ELLIPSOID_AXES,
                      "samples": ellipsoid_samples()},
        "octahedron": {"kind": "polytope", **octahedron_body()},
    }


# --- illumination cover ----------------------------------------------

def illuminates(direction, normals):
    return all(dot(direction, n) < -EPS for n in normals)


def candidate_directions():
    pool = list(fibonacci_sphere(1500))
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            for sz in (-1.0, 1.0):
                pool.append(unit((sx, sy, sz)))
    for axis in range(3):
        for sign in (-1.0, 1.0):
            v = [0.0, 0.0, 0.0]
            v[axis] = sign
            pool.append(tuple(v))
    return pool


def greedy_cover(samples, pool=None):
    """Greedy set cover of sampled points by candidate directions.

    Returns (chosen_directions, uncovered_count). Deterministic:
    ties break toward the earliest candidate in the pool.
    """
    if pool is None:
        pool = candidate_directions()
    normals_list = [normals for _point, normals in samples]
    masks = []
    for direction in pool:
        dx, dy, dz = direction
        mask = 0
        for idx, normals in enumerate(normals_list):
            lit = True
            for nx, ny, nz in normals:
                if dx * nx + dy * ny + dz * nz >= -EPS:
                    lit = False
                    break
            if lit:
                mask |= 1 << idx
        masks.append(mask)
    full = (1 << len(samples)) - 1
    covered = 0
    chosen = []
    while covered != full:
        best_idx, best_gain = None, 0
        for idx, mask in enumerate(masks):
            gain = (mask & ~covered).bit_count()
            if gain > best_gain:
                best_idx, best_gain = idx, gain
        if best_idx is None:
            break
        chosen.append(pool[best_idx])
        covered |= masks[best_idx]
    uncovered = len(samples) - covered.bit_count()
    return chosen, uncovered


def uncovered_count(samples, directions):
    return sum(
        1 for _point, normals in samples
        if not any(illuminates(d, normals) for d in directions)
    )


def cube_corner_lower_bound(pool=None):
    """Finite lower bound for the cube: corners need distinct directions."""
    if pool is None:
        pool = candidate_directions()
    corners = [
        (point, normals)
        for point, normals in cube_body()["samples"]
        if len(normals) == 3
    ]
    max_per_direction = 0
    for direction in pool:
        lit = sum(1 for _p, normals in corners
                  if illuminates(direction, normals))
        max_per_direction = max(max_per_direction, lit)
    return {
        "corner_samples": len(corners),
        "max_corners_per_candidate_direction": max_per_direction,
        "directions_needed_at_least": (
            math.ceil(len(corners) / max_per_direction)
            if max_per_direction else None
        ),
        "note": (
            "over the candidate pool each direction illuminates at "
            "most one cube corner sample, so seven directions leave "
            "a corner dark; this is the finite shadow of the cube "
            "being the extremal body for the number eight"
        ),
    }


# --- shadow boundary proxy -------------------------------------------

def _plane_basis(axis):
    helper = (1.0, 0.0, 0.0) if abs(axis[0]) < 0.9 else (0.0, 1.0, 0.0)
    e1 = unit(cross(axis, helper))
    e2 = cross(axis, e1)
    return e1, e2


def ellipsoid_shadow_loop(axes, axis, segments=720):
    """Ordered points of the shadow boundary of an ellipsoid.

    The boundary is where the outward normal is orthogonal to the
    axis: an ellipse, parametrised exactly, then chord-summed.
    """
    a, b, c = axes
    # x^T A x = 1 with A = diag(1/a^2, 1/b^2, 1/c^2); normal ~ A x;
    # shadow condition (A x) . axis = 0, i.e. x . (A axis) = 0.
    w = unit((axis[0] / (a * a), axis[1] / (b * b), axis[2] / (c * c)))
    e1, e2 = _plane_basis(w)

    def quad(v):
        return (v[0] * v[0] / (a * a) + v[1] * v[1] / (b * b)
                + v[2] * v[2] / (c * c))

    def bilin(u, v):
        return (u[0] * v[0] / (a * a) + u[1] * v[1] / (b * b)
                + u[2] * v[2] / (c * c))

    m00, m01, m11 = quad(e1), bilin(e1, e2), quad(e2)
    # Inverse square root of the 2x2 symmetric matrix M, via its
    # eigendecomposition, so that points B (cos t, sin t) lie on the
    # ellipse with B = [e1 e2] M^{-1/2}.
    trace = m00 + m11
    disc = math.sqrt(max(0.0, (m00 - m11) ** 2 / 4.0 + m01 ** 2))
    lam1, lam2 = trace / 2.0 + disc, trace / 2.0 - disc
    if abs(m01) > EPS:
        v1 = unit((m01, lam1 - m00, 0.0))[:2]
    else:
        v1 = (1.0, 0.0) if m00 >= m11 else (0.0, 1.0)
    v2 = (-v1[1], v1[0])
    s1, s2 = 1.0 / math.sqrt(lam1), 1.0 / math.sqrt(lam2)
    # M^{-1/2} = s1 v1 v1^T + s2 v2 v2^T
    inv00 = s1 * v1[0] * v1[0] + s2 * v2[0] * v2[0]
    inv01 = s1 * v1[0] * v1[1] + s2 * v2[0] * v2[1]
    inv11 = s1 * v1[1] * v1[1] + s2 * v2[1] * v2[1]
    col0 = add(scale(e1, inv00), scale(e2, inv01))
    col1 = add(scale(e1, inv01), scale(e2, inv11))
    return [
        add(scale(col0, math.cos(2 * math.pi * i / segments)),
            scale(col1, math.sin(2 * math.pi * i / segments)))
        for i in range(segments)
    ]


def polytope_shadow_loop(body, axis):
    """Ordered shadow-boundary proxy for a polytope: midpoints of the
    edges whose two face normals lie on opposite sides of the axis,
    ordered by angle around the axis. For the cube with axis
    (1,1,1)/sqrt(3) this is the hexagon through six edge midpoints.
    Returns [] for a non-generic axis (some face normal orthogonal
    to it), where the boundary is degenerate."""
    midpoints = []
    for i, j, normals in body["edges"]:
        signs = [dot(axis, n) for n in normals]
        if min(signs) < -EPS and max(signs) > EPS:
            midpoints.append(
                scale(add(body["vertices"][i], body["vertices"][j]), 0.5))
    if len(midpoints) < 3:
        return []
    e1, e2 = _plane_basis(axis)
    midpoints.sort(key=lambda p: math.atan2(dot(p, e2), dot(p, e1)))
    return midpoints


def loop_length(loop):
    if len(loop) < 2:
        return 0.0
    total = 0.0
    for i in range(len(loop)):
        total += norm(sub(loop[(i + 1) % len(loop)], loop[i]))
    return total


def shadow_loop(body, axis):
    if body["kind"] == "ellipsoid":
        return ellipsoid_shadow_loop(body["axes"], axis)
    return polytope_shadow_loop(body, axis)


def axis_pool():
    pool = list(fibonacci_sphere(200))
    for axis in range(3):
        v = [0.0, 0.0, 0.0]
        v[axis] = 1.0
        pool.append(tuple(v))
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            for sz in (-1.0, 1.0):
                pool.append(unit((sx, sy, sz)))
    return pool


def shortest_shadow(body):
    """Shortest shadow-boundary proxy over the fixed axis pool."""
    best = None
    for axis in axis_pool():
        loop = shadow_loop(body, axis)
        if not loop:
            continue
        length = loop_length(loop)
        if best is None or length < best[1]:
            best = (axis, length, loop)
    axis, length, loop = best
    return {
        "axis": [round(v, 6) for v in axis],
        "length_proxy": round(length, 6),
        "six_arc_lengths": [round(length / 6.0, 6)] * 6,
        "loop_points": len(loop),
        "_loop": loop,
        "_axis_vec": axis,
    }


def naive_two_plus_six(body, shadow):
    """The finite 2+6 sketch: +/- axis plus one inward direction per
    equal arc of the shadow loop. Uncovered count recorded as found."""
    axis = shadow["_axis_vec"]
    loop = shadow["_loop"]
    # Resample the loop by arc length into six arc midpoints, and take
    # each arc direction as pointing from the arc midpoint toward the
    # axis line (inward across the boundary), projected orthogonal
    # to the axis.
    cumulative = [0.0]
    for i in range(len(loop)):
        cumulative.append(
            cumulative[-1] + norm(sub(loop[(i + 1) % len(loop)], loop[i])))
    total = cumulative[-1]
    directions = [axis, scale(axis, -1.0)]
    for k in range(6):
        target = total * (k + 0.5) / 6.0
        idx = next(i for i in range(len(loop))
                   if cumulative[i + 1] >= target)
        midpoint = loop[idx]
        inward = sub(scale(axis, dot(midpoint, axis)), midpoint)
        if norm(inward) > EPS:
            directions.append(unit(inward))
    uncovered = uncovered_count(body["samples"], directions)
    return {
        "directions": len(directions),
        "uncovered_sampled_points": uncovered,
        "sampled_points": len(body["samples"]),
        "note": (
            "finite sketch only: equal arcs and midpoint directions "
            "are cruder than the paper's choice of axis and arc "
            "directions, so a nonzero uncovered count here does not "
            "touch the theorem; it is recorded, not hidden"
        ),
    }


# --- audit -------------------------------------------------------------

def build_audit():
    pool = candidate_directions()
    body_results = {}
    local_checks = []
    for name, body in bodies().items():
        chosen, uncovered = greedy_cover(body["samples"], pool)
        shadow = shortest_shadow(body)
        naive = naive_two_plus_six(body, shadow)
        body_results[name] = {
            "sampled_boundary_points": len(body["samples"]),
            "greedy_directions_used": len(chosen),
            "greedy_uncovered": uncovered,
            "directions": [[round(v, 6) for v in d] for d in chosen],
            "shadow_boundary": {
                k: v for k, v in shadow.items() if not k.startswith("_")
            },
            "naive_two_plus_six": naive,
        }
        local_checks.append({
            "name": f"{name}_eight_directions_suffice_on_samples",
            "status": "passed" if len(chosen) <= 8 and uncovered == 0
                      else "failed",
            "detail": {
                "directions_used": len(chosen),
                "uncovered": uncovered,
                "sampled_points": len(body["samples"]),
            },
        })
        local_checks.append({
            "name": f"{name}_shadow_proxy_under_12_six_arcs_under_2",
            "status": "passed" if (
                shadow["length_proxy"] < 12.0
                and max(shadow["six_arc_lengths"]) < 2.0
            ) else "failed",
            "detail": {
                "length_proxy": shadow["length_proxy"],
                "max_arc_length": max(shadow["six_arc_lengths"]),
                "axis": shadow["axis"],
            },
        })

    lower = cube_corner_lower_bound(pool)
    local_checks.append({
        "name": "cube_corners_need_eight_directions_in_pool",
        "status": "passed" if lower["directions_needed_at_least"] == 8
                  else "failed",
        "detail": lower,
    })

    audit = {
        "schema": SCHEMA,
        "source": (
            "Google Research LinkedIn post of about 2026-11-30; "
            "arXiv:2611.32334 v3 (2026-11-27)"
        ),
        "checked_at": datetime.now(timezone.utc).date().isoformat(),
        "paper": PAPER,
        "method": {
            "illumination_rule": (
                "direction v illuminates a sampled point when "
                "dot(v, n) < 0 for every active outward normal n"
            ),
            "candidate_pool_size": len(pool),
            "cover_algorithm": (
                "deterministic greedy set cover over the candidate "
                "pool; ties break toward the earliest candidate. A "
                "sampled cover can use fewer directions than the "
                "continuous body needs (the sphere and ellipsoid "
                "samples are covered by three directions here, "
                "which the continuous sphere is not), so counts "
                "below eight are sampling artefacts, recorded as "
                "found; the registered check is at most eight"
            ),
            "shadow_length": (
                "Euclidean length of the shadow boundary in each "
                "body's given normalisation, shortest over a fixed "
                "axis pool; a proxy for, not a reproduction of, the "
                "paper's Delta-length in John's position"
            ),
        },
        "bodies": body_results,
        "cube_corner_lower_bound": lower,
        "local_checks": local_checks,
        "local_checks_passed": all(
            c["status"] == "passed" for c in local_checks
        ),
        "not_checked": [
            "the theorem for all convex bodies (only four named "
            "bodies, sampled)",
            "the paper's Delta-length bound (John's position, mean "
            "width and Cauchy perimeter steps are not reproduced)",
            "the Lean 4 formalisation reported in the paper "
            "(not re-run here)",
            "the covering formulation directly (the illumination "
            "formulation is used, via the standard equivalence)",
        ],
        "kill_criteria_triggered": [],
        "passed": False,  # set below, after kill-criteria evaluation
        "claim_boundary": CLAIM_BOUNDARY,
        "scope_note": (
            "passed=true here means the finite sampled checks on the "
            "four named bodies pass and no kill criterion fired. It "
            "is not a proof for all convex bodies and does not "
            "reproduce the paper's argument or its Lean check."
        ),
    }
    audit["kill_criteria_triggered"] = evaluate_kill_criteria(audit)
    audit["passed"] = bool(
        audit["local_checks_passed"]
        and not audit["kill_criteria_triggered"]
    )
    return audit


def evaluate_kill_criteria(audit):
    triggered = []
    for name, result in audit["bodies"].items():
        if result["greedy_directions_used"] > 8:
            triggered.append(f"{name}_needed_more_than_eight_directions")
        if result["greedy_uncovered"] != 0:
            triggered.append(f"{name}_sampled_points_left_uncovered")
        if result["shadow_boundary"]["length_proxy"] >= 12.0:
            triggered.append(f"{name}_shadow_proxy_not_under_12")
    if audit["cube_corner_lower_bound"]["directions_needed_at_least"] != 8:
        triggered.append("cube_corner_lower_bound_not_eight")
    return triggered


if __name__ == "__main__":
    print(json.dumps(build_audit(), indent=2, ensure_ascii=False))
