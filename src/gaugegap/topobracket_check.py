"""Finite audit for a topology-optimized bracket reel
(@omen_automations, 2026-12-22): four roughly 317 g PLA brackets,
simulated failure loads flat 88 kg, lattice 255 kg, classic rib
737 kg (buckles), AI topology-optimized shape 1,610 kg. The
creator disclosed the loads are simulated, not measured, with
solid PLA at 50 MPa and load spread evenly, and that a real print
would likely hold less. The caption also states Claude wrote the
optimizer and that attempt 9 won.

This module does NOT reproduce the creator's geometry, mesh, load
case or failure loads: none of those were published, so the reel
numbers are recorded as reported_not_checked. It does four finite
things that are checkable in this sandbox:

1. Arithmetic audit of the reported numbers: pairwise ratios and
   strength-to-weight. The headline "18x stronger" is against the
   flat baseline; against the engineer-drawn rib it is about 2.2x.
2. An independent 2D topology-optimization toy: SIMP (Solid
   Isotropic Material with Penalization, Bendsøe 1989, after
   Bendsøe and Kikuchi 1988) on a 24x12 cantilever grid with a
   small pure-Python Q4 plane-stress FEM solver (preconditioned
   conjugate gradient, element-wise matvec). At equal mass
   fraction it compares compliance (load times displacement;
   lower is stiffer) against flat-strip, lattice-grid, rib-like
   and uniform-density baselines. Linear-elastic compliance is
   not a failure load, and a 2D cantilever is not the creator's
   3D bracket; the toy checks direction and rough magnitude of
   material redistribution, nothing more.
3. A derating model: printed-PLA scenario factors (layer
   adhesion / orientation, voids and infill, load concentration
   and defects) applied to the reported 1,610 kg to give a
   real-print range. Factors are stated assumptions anchored to
   published printed-PLA measurements, not measurements of this
   part.
4. A plate-buckling sanity check: classical elastic plate
   buckling stress for a thin rib, showing buckling below the
   50 MPa material strength is plausible for thin ribs, which is
   the failure mode the reel reports for the classic rib.

CLAIM BOUNDARY
--------------
Finite arithmetic, a 2D linear-elastic toy, stated derating
scenarios and a classical buckling estimate only. Nothing here
reproduces the creator's simulation, prints a bracket, or
measures a failure load. Reel numbers whose geometry and load
case were not published are recorded as reported_not_checked.
"""
from __future__ import annotations

import json
import math
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

CLAIM_BOUNDARY = (
    "Finite arithmetic, a 2D linear-elastic SIMP toy, stated "
    "printed-PLA derating scenarios and a classical plate-"
    "buckling estimate only; nothing here reproduces the "
    "creator's 3D simulation or measures a printed bracket, and "
    "reel numbers without published geometry are recorded as "
    "reported_not_checked."
)

# Reported reel numbers (@omen_automations caption, 2026-12-22).
# Geometry, mesh and exact load case were not published.
REEL_MASS_G = 317.0
REEL_LOADS_KG = {
    "flat": 88.0,
    "lattice": 255.0,
    "classic_rib": 737.0,
    "ai_topology_optimized": 1610.0,
}
REEL_PLA_STRENGTH_MPA = 50.0


# ------------------------------------------------------------------
# 1. Arithmetic audit of the reported numbers
# ------------------------------------------------------------------

def reel_ratios() -> dict:
    loads = REEL_LOADS_KG
    ai = loads["ai_topology_optimized"]
    return {
        "ai_vs_flat": ai / loads["flat"],
        "ai_vs_lattice": ai / loads["lattice"],
        "ai_vs_classic_rib": ai / loads["classic_rib"],
        "classic_rib_vs_flat": loads["classic_rib"] / loads["flat"],
        "lattice_vs_flat": loads["lattice"] / loads["flat"],
        "ordering_flat_lt_lattice_lt_rib_lt_ai": (
            loads["flat"] < loads["lattice"]
            < loads["classic_rib"] < ai
        ),
    }


def strength_to_weight() -> dict:
    """Reported failure load per gram of bracket, and load as a
    multiple of the bracket's own weight."""
    return {
        name: {
            "load_kg": load,
            "kg_per_gram": load / REEL_MASS_G,
            "times_own_weight": load / (REEL_MASS_G / 1000.0),
        }
        for name, load in REEL_LOADS_KG.items()
    }


# ------------------------------------------------------------------
# 2. Pure-Python Q4 FEM + SIMP toy
# ------------------------------------------------------------------

def element_stiffness(youngs: float = 1.0, nu: float = 0.3):
    """8x8 stiffness of a unit-square Q4 plane-stress element,
    unit thickness, 2x2 Gauss integration. Node order
    (0,0), (1,0), (1,1), (0,1)."""
    d = youngs / (1.0 - nu * nu)
    c = [[d, d * nu, 0.0],
         [d * nu, d, 0.0],
         [0.0, 0.0, d * (1.0 - nu) / 2.0]]
    ke = [[0.0] * 8 for _ in range(8)]
    g = 1.0 / math.sqrt(3.0)
    for xi in (-g, g):
        for eta in (-g, g):
            dn_dxi = [-(1 - eta) / 4, (1 - eta) / 4,
                      (1 + eta) / 4, -(1 + eta) / 4]
            dn_deta = [-(1 - xi) / 4, -(1 + xi) / 4,
                       (1 + xi) / 4, (1 - xi) / 4]
            # unit square from [-1,1]^2: d/dx = 2 d/dxi, detJ = 1/4
            dn_dx = [2.0 * v for v in dn_dxi]
            dn_dy = [2.0 * v for v in dn_deta]
            b = [[0.0] * 8 for _ in range(3)]
            for i in range(4):
                b[0][2 * i] = dn_dx[i]
                b[1][2 * i + 1] = dn_dy[i]
                b[2][2 * i] = dn_dy[i]
                b[2][2 * i + 1] = dn_dx[i]
            cb = [[sum(c[r][k] * b[k][j] for k in range(3))
                   for j in range(8)] for r in range(3)]
            for i in range(8):
                for j in range(8):
                    ke[i][j] += 0.25 * sum(b[r][i] * cb[r][j]
                                            for r in range(3))
    return ke


KE = element_stiffness()


class Cantilever:
    """nx by ny unit elements, left edge clamped, unit downward
    point load at the middle node of the right edge."""

    def __init__(self, nx: int, ny: int):
        self.nx, self.ny = nx, ny
        self.elems = []
        for ey in range(ny):
            for ex in range(nx):
                nodes = [ey * (nx + 1) + ex,
                         ey * (nx + 1) + ex + 1,
                         (ey + 1) * (nx + 1) + ex + 1,
                         (ey + 1) * (nx + 1) + ex]
                dofs = []
                for node in nodes:
                    dofs += [2 * node, 2 * node + 1]
                self.elems.append(dofs)
        self.ndof = 2 * (nx + 1) * (ny + 1)
        self.fixed = set()
        for ey in range(ny + 1):
            node = ey * (nx + 1)
            self.fixed.add(2 * node)
            self.fixed.add(2 * node + 1)
        self.tip_node = (ny // 2) * (nx + 1) + nx
        self.force = {2 * self.tip_node + 1: -1.0}


def solve(mesh: Cantilever, densities, penal: float = 3.0,
          emin: float = 1e-9, u0=None, tol: float = 1e-8,
          max_iter: int = 2000):
    """Solve K u = f with SIMP stiffness scaling
    E_e = emin + (1-emin) * density^penal (E0 = 1) by Jacobi-
    preconditioned conjugate gradient with element-wise matvec.
    Returns (displacements, compliance, cg_iterations)."""
    scale = [emin + (1.0 - emin) * (d ** penal) for d in densities]
    free = [i for i in range(mesh.ndof) if i not in mesh.fixed]
    index = {dof: i for i, dof in enumerate(free)}
    edofs = [[index.get(dof, -1) for dof in dofs]
             for dofs in mesh.elems]
    rhs = [mesh.force.get(dof, 0.0) for dof in free]
    n = len(free)

    def matvec(x):
        y = [0.0] * n
        for e, ed in enumerate(edofs):
            s = scale[e]
            ue = [x[i] if i >= 0 else 0.0 for i in ed]
            for i in range(8):
                ii = ed[i]
                if ii < 0:
                    continue
                row = KE[i]
                acc = 0.0
                for j in range(8):
                    acc += row[j] * ue[j]
                y[ii] += s * acc
        return y

    diag = [0.0] * n
    for e, ed in enumerate(edofs):
        s = scale[e]
        for i in range(8):
            if ed[i] >= 0:
                diag[ed[i]] += s * KE[i][i]

    x = [0.0] * n if u0 is None else [u0[dof] for dof in free]
    ax = matvec(x)
    r = [rhs[i] - ax[i] for i in range(n)]
    z = [r[i] / diag[i] if diag[i] > 0 else r[i] for i in range(n)]
    p = z[:]
    rz = sum(r[i] * z[i] for i in range(n))
    rhs_norm = math.sqrt(sum(v * v for v in rhs)) or 1.0
    iterations = 0
    for iterations in range(1, max_iter + 1):
        ap = matvec(p)
        pap = sum(p[i] * ap[i] for i in range(n))
        if pap <= 0:
            break
        alpha = rz / pap
        for i in range(n):
            x[i] += alpha * p[i]
            r[i] -= alpha * ap[i]
        if math.sqrt(sum(v * v for v in r)) < tol * rhs_norm:
            break
        z = [r[i] / diag[i] if diag[i] > 0 else r[i]
             for i in range(n)]
        rz_new = sum(r[i] * z[i] for i in range(n))
        beta = rz_new / rz
        rz = rz_new
        for i in range(n):
            p[i] = z[i] + beta * p[i]

    u = [0.0] * mesh.ndof
    for i, dof in enumerate(free):
        u[dof] = x[i]
    compliance = sum(f * u[dof] for dof, f in mesh.force.items())
    return u, compliance, iterations


def analytic_cantilever_check(nx: int = 30, ny: int = 6) -> dict:
    """Solid beam, unit load: FEM tip deflection against the
    Euler-Bernoulli closed form delta = P L^3 / (3 E I),
    I = H^3 / 12 for unit thickness. Shear deformation and the
    clamped-edge effect make exact agreement unexpected; the
    check is agreement within a stated tolerance."""
    mesh = Cantilever(nx, ny)
    u, compliance, cg = solve(mesh, [1.0] * (nx * ny))
    tip = abs(u[2 * mesh.tip_node + 1])
    inertia = ny ** 3 / 12.0
    euler_bernoulli = nx ** 3 / (3.0 * inertia)
    return {
        "grid": [nx, ny],
        "fem_tip_deflection": tip,
        "euler_bernoulli_tip_deflection": euler_bernoulli,
        "ratio_fem_over_eb": tip / euler_bernoulli,
        "compliance": compliance,
        "cg_iterations": cg,
    }


def _normalize_to_volume(weights, volume_fraction: float):
    """Scale/clip a weight field to mean = volume_fraction,
    densities in [0.001, 1]."""
    lo, hi = 0.0, 100.0
    densities = weights[:]
    for _ in range(80):
        s = (lo + hi) / 2.0
        densities = [min(1.0, max(0.001, s * w)) for w in weights]
        if sum(densities) / len(densities) > volume_fraction:
            hi = s
        else:
            lo = s
    return densities


def baseline_densities(nx: int, ny: int, volume_fraction: float):
    """Equal-mass hand-drawn baselines on the toy grid."""
    flat_w, lattice_w, rib_w = [], [], []
    for ey in range(ny):
        for ex in range(nx):
            # flat: centred horizontal strip
            if 4 <= ey <= 7:
                flat_w.append(1.0)
            elif ey in (3, 8):
                flat_w.append(0.4)
            else:
                flat_w.append(0.0)
            # lattice: outer frame plus regular internal grid walls
            lattice_w.append(
                1.0 if (ex in (0, nx - 1) or ey in (0, ny - 1)
                        or ex % 4 == 0 or ey % 3 == 0) else 0.0)
            # rib-like: top/bottom chords, end posts, X diagonals
            v = 0.0
            if ey in (0, 1, ny - 2, ny - 1) or ex in (0, 1, nx - 2, nx - 1):
                v = 1.0
            diag = ex * (ny - 1) / (nx - 1)
            if abs(ey - diag) < 1.2 or abs((ny - 1 - ey) - diag) < 1.2:
                v = max(v, 0.8)
            rib_w.append(v)
    return {
        "flat_strip": _normalize_to_volume(flat_w, volume_fraction),
        "lattice_grid": _normalize_to_volume(lattice_w, volume_fraction),
        "rib_like": _normalize_to_volume(rib_w, volume_fraction),
        "uniform_density": [volume_fraction] * (nx * ny),
    }


def simp_optimize(nx: int = 24, ny: int = 12,
                  volume_fraction: float = 0.4, iterations: int = 30,
                  penal: float = 3.0) -> dict:
    """Classic SIMP compliance minimization: optimality-criteria
    update, sensitivity filter radius 1.5 elements, move limit
    0.2, density floor 0.001. Returns density field, compliance
    history (including the uniform start) and final compliance."""
    mesh = Cantilever(nx, ny)
    ne = nx * ny
    densities = [volume_fraction] * ne

    neighbours = []
    for ey in range(ny):
        for ex in range(nx):
            lst = []
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    xx, yy = ex + dx, ey + dy
                    if 0 <= xx < nx and 0 <= yy < ny:
                        w = 1.5 - math.hypot(dx, dy)
                        if w > 0:
                            lst.append((yy * nx + xx, w))
            neighbours.append(lst)

    history = []
    u = None
    for _ in range(iterations):
        u, compliance, _cg = solve(mesh, densities, penal=penal, u0=u)
        history.append(compliance)
        sens = []
        for e, dofs in enumerate(mesh.elems):
            ue = [u[d] for d in dofs]
            ce = sum(ue[i] * sum(KE[i][j] * ue[j] for j in range(8))
                     for i in range(8))
            sens.append(-penal * (densities[e] ** (penal - 1.0)) * ce)
        filtered = []
        for e in range(ne):
            num = sum(w * densities[j] * sens[j]
                      for j, w in neighbours[e])
            den = densities[e] * sum(w for _j, w in neighbours[e])
            filtered.append(num / den if den > 0 else sens[e])
        lo, hi, move = 1e-9, 1e9, 0.2
        new = densities[:]
        for _bisect in range(60):
            lam = math.sqrt(lo * hi)
            new = []
            for e in range(ne):
                val = densities[e] * math.sqrt(
                    max(0.0, -filtered[e]) / lam)
                val = max(0.001, max(densities[e] - move,
                                     min(1.0, min(densities[e] + move,
                                                  val))))
                new.append(val)
            if sum(new) / ne > volume_fraction:
                lo = lam
            else:
                hi = lam
        densities = new

    u, compliance, _cg = solve(mesh, densities, penal=penal, u0=u)
    history.append(compliance)
    return {
        "densities": densities,
        "compliance_history": history,
        "final_compliance": compliance,
        "volume_fraction_actual": sum(densities) / ne,
    }


def ascii_shape(densities, nx: int, ny: int) -> list:
    rows = []
    for ey in range(ny - 1, -1, -1):
        rows.append("".join(
            "#" if densities[ey * nx + ex] > 0.5
            else ("+" if densities[ey * nx + ex] > 0.2 else ".")
            for ex in range(nx)))
    return rows


def toy_comparison(nx: int = 24, ny: int = 12,
                   volume_fraction: float = 0.4,
                   iterations: int = 30) -> dict:
    mesh = Cantilever(nx, ny)
    baselines = {}
    for name, dens in baseline_densities(nx, ny, volume_fraction).items():
        _u, compliance, _cg = solve(mesh, dens)
        baselines[name] = {
            "compliance": compliance,
            "volume_fraction_actual": sum(dens) / len(dens),
        }
    simp = simp_optimize(nx, ny, volume_fraction, iterations)
    final = simp["final_compliance"]
    return {
        "grid": [nx, ny],
        "volume_fraction": volume_fraction,
        "iterations": iterations,
        "load": "unit downward point load, right-edge middle node; "
                "left edge clamped",
        "objective": "linear-elastic compliance (lower is stiffer); "
                     "not a failure load",
        "baselines": baselines,
        "simp_final_compliance": final,
        "simp_compliance_history": simp["compliance_history"],
        "simp_volume_fraction_actual": simp["volume_fraction_actual"],
        "stiffness_ratio_vs_baseline": {
            name: b["compliance"] / final
            for name, b in baselines.items()
        },
        "simp_shape_ascii": ascii_shape(simp["densities"], nx, ny),
        "uniform_density_caveat": (
            "uniform density 0.4 carries SIMP penalization "
            "(stiffness scales as density^3), so its compliance "
            "is not a solid-material baseline; flat_strip, "
            "lattice_grid and rib_like are the solid equal-mass "
            "comparisons"),
    }


# ------------------------------------------------------------------
# 3. Printed-PLA derating scenarios
# ------------------------------------------------------------------

# Scenario factors are stated assumptions anchored to published
# printed-PLA measurements (see docs/topobracket-claimcheck.md):
# upright orientation lost 37.9% of tensile strength to interlayer
# separation in one 2026 FDM study (factor 0.62); a manufacturer
# datasheet puts PLA bending strength across layers at 89% of
# in-plane (factor 0.89); raising infill 40% -> 80% raised
# tensile strength about 35% in cited work, so voids/infill
# factors below 1 are the norm unless printed fully solid.
DERATING_SCENARIOS = {
    "best_case_print": {
        "layer_adhesion_orientation": 0.90,
        "voids_infill": 1.00,
        "load_concentration_defects": 0.85,
        "description": "fully solid, load carried in-plane, even "
                       "load spread close to the simulation",
    },
    "typical_print": {
        "layer_adhesion_orientation": 0.75,
        "voids_infill": 0.85,
        "load_concentration_defects": 0.75,
        "description": "mixed orientation, near-solid infill, "
                       "ordinary stress concentrations and defects",
    },
    "poor_print": {
        "layer_adhesion_orientation": 0.62,
        "voids_infill": 0.75,
        "load_concentration_defects": 0.65,
        "description": "layers pulled across the load path, "
                       "voids, sharp concentrations",
    },
}


def derating_scenarios(reported_load_kg: float = 1610.0) -> dict:
    out = {}
    for name, factors in DERATING_SCENARIOS.items():
        combined = (factors["layer_adhesion_orientation"]
                    * factors["voids_infill"]
                    * factors["load_concentration_defects"])
        out[name] = {
            "factors": {k: v for k, v in factors.items()
                        if k != "description"},
            "description": factors["description"],
            "combined_factor": combined,
            "derated_load_kg": reported_load_kg * combined,
        }
    loads = [v["derated_load_kg"] for v in out.values()]
    out["range_kg"] = [min(loads), max(loads)]
    return out


# ------------------------------------------------------------------
# 4. Thin-rib plate buckling sanity check
# ------------------------------------------------------------------

def plate_buckling_stress_mpa(thickness_mm: float, width_mm: float,
                              youngs_mpa: float = 3400.0,
                              nu: float = 0.35,
                              k: float = 4.0) -> float:
    """Classical elastic buckling stress of a simply supported
    rectangular plate under uniaxial compression:
    sigma_cr = k pi^2 E / (12 (1-nu^2)) * (t/b)^2.
    E = 3.4 GPa is a typical PLA modulus; k = 4 is the long
    simply-supported plate value. Illustrative parameters: the
    creator's rib dimensions were not published."""
    return (k * math.pi ** 2 * youngs_mpa
            / (12.0 * (1.0 - nu * nu))
            * (thickness_mm / width_mm) ** 2)


def buckling_sanity() -> dict:
    cases = {}
    for thickness, width in [(2.0, 60.0), (3.0, 60.0), (4.0, 60.0),
                             (3.0, 40.0), (5.0, 60.0)]:
        sigma = plate_buckling_stress_mpa(thickness, width)
        cases[f"t{thickness:g}mm_b{width:g}mm"] = {
            "thickness_mm": thickness,
            "width_mm": width,
            "buckling_stress_mpa": sigma,
            "below_50mpa_material_strength": sigma < REEL_PLA_STRENGTH_MPA,
        }
    # thickness/width ratio where buckling stress equals 50 MPa
    coeff = (4.0 * math.pi ** 2 * 3400.0
             / (12.0 * (1.0 - 0.35 ** 2)))
    threshold = math.sqrt(REEL_PLA_STRENGTH_MPA / coeff)
    return {
        "model": "simply supported plate, k=4, E=3400 MPa, nu=0.35; "
                 "rib dimensions illustrative, not published",
        "cases": cases,
        "thickness_over_width_at_50mpa": threshold,
        "reading": "ribs thinner than about "
                   f"{threshold:.3f} of their width buckle "
                   "elastically below the 50 MPa material strength "
                   "in this model, so a buckling failure of the "
                   "classic rib before material failure is "
                   "plausible for thin ribs",
    }


# ------------------------------------------------------------------
# Audit assembly
# ------------------------------------------------------------------

def evaluate_kill_criteria(audit: dict) -> list:
    ratios = audit["reel_arithmetic"]["ratios"]
    toy = audit["toy_simp"]
    derating = audit["derating"]
    buckling = audit["buckling"]
    history = toy["simp_compliance_history"]
    checks = [
        ("ai_vs_flat_ratio_is_about_18x",
         abs(ratios["ai_vs_flat"] - 18.295) < 0.01),
        ("ai_vs_rib_ratio_is_about_2p2x_not_18x",
         abs(ratios["ai_vs_classic_rib"] - 2.184) < 0.01),
        ("fem_tip_deflection_within_10pct_of_euler_bernoulli",
         abs(audit["fem_analytic_check"]["ratio_fem_over_eb"] - 1.0)
         < 0.10),
        ("simp_compliance_improves_over_iterations",
         history[-1] < history[0]
         and all(history[i + 1] <= history[i] * 1.02
                 for i in range(len(history) - 1))),
        ("simp_beats_equal_mass_flat_lattice_and_rib_baselines",
         all(toy["simp_final_compliance"] < b["compliance"]
             for name, b in toy["baselines"].items()
             if name != "uniform_density")),
        ("simp_volume_fraction_held",
         abs(toy["simp_volume_fraction_actual"]
             - toy["volume_fraction"]) < 0.01),
        ("derating_range_below_reported_simulated_load",
         derating["range_kg"][1] < REEL_LOADS_KG["ai_topology_optimized"]
         and derating["range_kg"][0] > 0),
        ("thin_rib_buckles_below_material_strength_in_model",
         buckling["cases"]["t3mm_b60mm"]
         ["below_50mpa_material_strength"]),
        ("reel_numbers_recorded_not_checked",
         audit["reel_numbers_status"] == "reported_not_checked"),
    ]
    return [{"criterion": name, "passed": bool(ok)}
            for name, ok in checks]


@lru_cache(maxsize=1)
def build_audit() -> dict:
    audit = {
        "id": "topobracket-0001",
        "checked_at": datetime.now(timezone.utc).date().isoformat(),
        "claim_boundary": CLAIM_BOUNDARY,
        "source": "@omen_automations reel, 2026-12-22; caption and "
                  "transcript as saved in the commissioning "
                  "workspace",
        "reel_numbers_status": "reported_not_checked",
        "reel_reported": {
            "mass_g_each_about": REEL_MASS_G,
            "simulated_loads_kg": REEL_LOADS_KG,
            "material": "solid PLA, 50 MPa, load spread evenly, "
                        "simulated not measured (creator "
                        "disclosure)",
            "optimizer": "Claude wrote the optimizer; simulate, "
                         "delete non-load-bearing material, move "
                         "material to weakest spot, iterate; "
                         "attempt 9 won (creator statement)",
        },
        "reel_arithmetic": {
            "ratios": reel_ratios(),
            "strength_to_weight": strength_to_weight(),
        },
        "fem_analytic_check": analytic_cantilever_check(),
        "toy_simp": toy_comparison(),
        "derating": derating_scenarios(),
        "buckling": buckling_sanity(),
        "not_checked": [
            "creator geometry, mesh, boundary conditions and "
            "failure criterion (not published); reel loads are "
            "reported_not_checked",
            "whether Claude in fact wrote the optimizer, and "
            "attempts 1-8 (creator statement only)",
            "any printed bracket or measured failure load",
            "3D effects, stress-based failure, fatigue, creep "
            "and temperature (toy is 2D linear-elastic "
            "compliance only)",
        ],
    }
    audit["kill_criteria"] = evaluate_kill_criteria(audit)
    audit["passed"] = all(c["passed"] for c in audit["kill_criteria"])
    return audit


def main() -> None:
    audit = build_audit()
    root = Path(__file__).resolve().parents[2]
    out = root / "evidence" / "topobracket-0001.audit.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(audit, indent=2) + "\n")
    ratios = audit["reel_arithmetic"]["ratios"]
    toy = audit["toy_simp"]
    print(f"passed: {audit['passed']}")
    print(f"reel ratios: AI vs flat {ratios['ai_vs_flat']:.2f}x, "
          f"vs rib {ratios['ai_vs_classic_rib']:.2f}x")
    print(f"toy SIMP compliance {toy['simp_final_compliance']:.1f} "
          f"vs flat {toy['baselines']['flat_strip']['compliance']:.1f}, "
          f"lattice {toy['baselines']['lattice_grid']['compliance']:.1f}, "
          f"rib {toy['baselines']['rib_like']['compliance']:.1f}")
    print(f"derated real-print range kg: "
          f"{audit['derating']['range_kg'][0]:.0f}-"
          f"{audit['derating']['range_kg'][1]:.0f}")
    print(f"evidence written to {out}")


if __name__ == "__main__":
    main()
