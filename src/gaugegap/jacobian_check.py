"""Finite exact check of the Alpoge Jacobian-conjecture
counterexample map (announced 2026-07-19/20, credited to Claude
Fable 5, question posed by Akhil Mathew):

    P = (1+xy)^3 z + y^2 (1+xy)(4+3xy)
    Q = y + 3x(1+xy)^2 z + 3x y^2 (4+3xy)
    R = 2x - 3x^2 y - x^3 z

The Jacobian conjecture (Keller, 1939; Smale problem 16) asked
whether every polynomial map C^n -> C^n with nonzero constant
Jacobian determinant has a polynomial inverse. This packet checks,
in exact rational arithmetic with no floats in any core claim:

1. det J(F) is identically the constant -2, computed symbolically
   with multivariate polynomials over Fraction implemented here.
2. Three distinct rational points (0,0,-1/4), (1,-3/2,13/2),
   (-1,3/2,13/2) all map to (-1/4,0,0), so F is not injective and
   has no inverse of any kind.
3. The normalized map (-P/2, Q, R) has determinant identically 1
   and the same collision (image (1/8,0,0)).
4. Identity padding to n=4 and n=5 keeps the determinant at -2
   and preserves the collision, which is the standard step from
   dimension 3 to every dimension at least 3.
5. A cubic identity: for target (p,q,r) = F(x,y,z), the
   x-coordinate satisfies A x^3 + (4-3qr) x - 2r = 0 with
   A = 27 p^2 r^2 - 18 p q r + 16 p + q^3 r - q^2, verified as a
   polynomial identity by substitution. At the collision target
   this is -4x^3 + 4x = 0, roots x = 0, 1, -1. This bounds the
   number of distinct x-coordinates in a fiber; the reported
   generic fiber degree of 3 is recorded, not re-derived in full.
6. Random rational-point evaluations of the Jacobian entries as a
   cross-check of the symbolic determinant.

CLAIM BOUNDARY
--------------
Exact check of this one explicit map only. Nothing here bears on
the two-dimensional (plane) Jacobian conjecture, which remains
open, and nothing here re-runs the Lean or Isabelle/HOL
formalizations; those are recorded as reported. Attribution of
the discovery process (who or what found the map, and how) is
recorded as reported_not_checked: the arithmetic does not depend
on it.
"""
from __future__ import annotations

import itertools
import json
import random
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

CLAIM_BOUNDARY = (
    "Exact rational check of one explicit polynomial map only; "
    "nothing here bears on the open two-dimensional Jacobian "
    "conjecture, re-runs the Lean or Isabelle/HOL formalizations, "
    "or verifies how the map was found."
)

SCHEMA = "gaugegap.jacobian_check_audit.v1"

SOURCE = {
    "announcement": "Levent Alpoge, 2026-07-19/20 (posted evening "
                    "of 19 July US time, 02:19 UTC 20 July)",
    "credited": "Claude Fable 5 (Anthropic), as credited by Alpoge",
    "question_by": "Akhil Mathew, as credited by Alpoge",
    "tao_digestion": "Terence Tao, 2026-07-21",
    "gallagher_family": "infinite family, 2026-07-20 (reported)",
    "speyer_explanation": "tangent-sweep geometric explanation, "
                          "2026-07-23 (reported)",
    "formalizations": "Lean 4 and Isabelle/HOL (AFP) "
                      "formalizations reported; not re-run here",
    "conjecture_origin": "Keller 1939; plane case stated by Kraus "
                         "1884 with a flawed argument; Smale "
                         "problem 16 (1998 list)",
}


class Poly:
    """Multivariate polynomial over Fraction.

    terms maps an exponent tuple (length nvars) to a nonzero
    Fraction coefficient.
    """

    def __init__(self, nvars, terms=None):
        self.nvars = nvars
        self.terms = {}
        for exp, coeff in (terms or {}).items():
            coeff = Fraction(coeff)
            if coeff:
                assert len(exp) == nvars
                self.terms[tuple(exp)] = coeff

    @classmethod
    def constant(cls, nvars, value):
        return cls(nvars, {(0,) * nvars: Fraction(value)})

    @classmethod
    def var(cls, nvars, i):
        exp = [0] * nvars
        exp[i] = 1
        return cls(nvars, {tuple(exp): Fraction(1)})

    def _check(self, other):
        assert self.nvars == other.nvars

    def __add__(self, other):
        self._check(other)
        terms = dict(self.terms)
        for exp, coeff in other.terms.items():
            terms[exp] = terms.get(exp, Fraction(0)) + coeff
        return Poly(self.nvars, terms)

    def __neg__(self):
        return Poly(self.nvars,
                    {e: -c for e, c in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if isinstance(other, (int, Fraction)):
            return Poly(self.nvars,
                        {e: c * other for e, c in self.terms.items()})
        self._check(other)
        terms = {}
        for e1, c1 in self.terms.items():
            for e2, c2 in other.terms.items():
                exp = tuple(a + b for a, b in zip(e1, e2))
                terms[exp] = terms.get(exp, Fraction(0)) + c1 * c2
        return Poly(self.nvars, terms)

    __rmul__ = __mul__

    def __pow__(self, k):
        result = Poly.constant(self.nvars, 1)
        for _ in range(k):
            result = result * self
        return result

    def __eq__(self, other):
        return (isinstance(other, Poly)
                and self.nvars == other.nvars
                and self.terms == other.terms)

    def is_constant(self, value=None):
        if any(any(exp) for exp in self.terms):
            return False
        if value is None:
            return True
        return self.constant_value() == Fraction(value)

    def constant_value(self):
        return self.terms.get((0,) * self.nvars, Fraction(0))

    def total_degree(self):
        return max((sum(e) for e in self.terms), default=0)

    def deriv(self, i):
        terms = {}
        for exp, coeff in self.terms.items():
            if exp[i]:
                new = list(exp)
                factor = new[i]
                new[i] -= 1
                terms[tuple(new)] = coeff * factor
        return Poly(self.nvars, terms)

    def evaluate(self, point):
        assert len(point) == self.nvars
        total = Fraction(0)
        for exp, coeff in self.terms.items():
            term = coeff
            for value, power in zip(point, exp):
                term *= Fraction(value) ** power
            total += term
        return total

    def compose(self, images):
        """Substitute images[i] (Poly in m vars) for variable i."""
        m = images[0].nvars
        result = Poly.constant(m, 0)
        for exp, coeff in self.terms.items():
            term = Poly.constant(m, coeff)
            for image, power in zip(images, exp):
                term = term * (image ** power)
            result = result + term
        return result


def alpoge_map(nvars=3):
    """The map F in nvars >= 3 variables, identity past the third."""
    assert nvars >= 3
    x, y, z = (Poly.var(nvars, i) for i in range(3))
    one = Poly.constant(nvars, 1)
    u = one + x * y
    p = u ** 3 * z + y ** 2 * u * (Poly.constant(nvars, 4)
                                   + 3 * x * y)
    q = y + 3 * x * u ** 2 * z + 3 * x * y ** 2 * (
        Poly.constant(nvars, 4) + 3 * x * y)
    r = 2 * x - 3 * x ** 2 * y - x ** 3 * z
    return [p, q, r] + [Poly.var(nvars, i)
                        for i in range(3, nvars)]


def jacobian_matrix(components):
    n = len(components)
    return [[components[i].deriv(j) for j in range(n)]
            for i in range(n)]


def determinant(matrix):
    n = len(matrix)
    nvars = matrix[0][0].nvars
    total = Poly.constant(nvars, 0)
    for perm in itertools.permutations(range(n)):
        inversions = sum(
            1 for a in range(n) for b in range(a + 1, n)
            if perm[a] > perm[b])
        term = Poly.constant(nvars, -1 if inversions % 2 else 1)
        for i in range(n):
            term = term * matrix[i][perm[i]]
        total = total + term
    return total


COLLISION_POINTS = [
    (Fraction(0), Fraction(0), Fraction(-1, 4)),
    (Fraction(1), Fraction(-3, 2), Fraction(13, 2)),
    (Fraction(-1), Fraction(3, 2), Fraction(13, 2)),
]
COLLISION_IMAGE = (Fraction(-1, 4), Fraction(0), Fraction(0))


def evaluate_map(components, point):
    return tuple(c.evaluate(point) for c in components)


def cubic_fiber_identity():
    """Verify A x^3 + (4-3qr) x - 2r = 0 on the image, exactly.

    A(p,q,r) = 27 p^2 r^2 - 18 p q r + 16 p + q^3 r - q^2.
    Substituting (p,q,r) = F(x,y,z) must give the zero polynomial.
    """
    p, q, r = (Poly.var(3, i) for i in range(3))
    a = (27 * p ** 2 * r ** 2 - 18 * p * q * r + 16 * p
         + q ** 3 * r - q ** 2)
    x = Poly.var(3, 0)
    components = alpoge_map(3)
    lhs = (a.compose(components) * x ** 3
           + (Poly.constant(3, 4)
              - 3 * components[1] * components[2]) * x
           - 2 * components[2])
    # Cubic at the collision target, coefficients in x.
    a_at_target = a.evaluate(COLLISION_IMAGE)
    return {
        "identity_is_zero_polynomial": lhs.terms == {},
        "a_at_collision_target": str(a_at_target),
        "cubic_at_collision_target": (
            f"{a_at_target} x^3 + 4 x = 0, roots x = 0, 1, -1"),
        "collision_x_coordinates": [
            str(pt[0]) for pt in COLLISION_POINTS],
    }


def random_point_crosscheck(trials=200, seed=20260719):
    rng = random.Random(seed)
    components = alpoge_map(3)
    jac = jacobian_matrix(components)
    for _ in range(trials):
        point = tuple(
            Fraction(rng.randint(-20, 20), rng.randint(1, 9))
            for _ in range(3))
        numeric = [[jac[i][j].evaluate(point) for j in range(3)]
                   for i in range(3)]
        det = (
            numeric[0][0] * (numeric[1][1] * numeric[2][2]
                             - numeric[1][2] * numeric[2][1])
            - numeric[0][1] * (numeric[1][0] * numeric[2][2]
                               - numeric[1][2] * numeric[2][0])
            + numeric[0][2] * (numeric[1][0] * numeric[2][1]
                               - numeric[1][1] * numeric[2][0]))
        if det != Fraction(-2):
            return {"trials": trials, "all_minus_two": False}
    return {"trials": trials, "all_minus_two": True}


def tamper_check():
    """Perturbing one coefficient breaks constancy of det."""
    components = alpoge_map(3)
    x, y, z = (Poly.var(3, i) for i in range(3))
    tampered = list(components)
    tampered[0] = components[0] + x * y * z
    det = determinant(jacobian_matrix(tampered))
    return {
        "perturbation": "P -> P + xyz",
        "determinant_still_constant": det.is_constant(),
        "determinant_terms": len(det.terms),
    }


def build_audit():
    components = alpoge_map(3)
    det = determinant(jacobian_matrix(components))
    images = [evaluate_map(components, pt)
              for pt in COLLISION_POINTS]

    normalized = [components[0] * Fraction(-1, 2),
                  components[1], components[2]]
    det_normalized = determinant(jacobian_matrix(normalized))
    normalized_images = [evaluate_map(normalized, pt)
                         for pt in COLLISION_POINTS]

    padding = {}
    for n in (4, 5):
        padded = alpoge_map(n)
        det_n = determinant(jacobian_matrix(padded))
        pts = [pt + (Fraction(7),) * (n - 3)
               for pt in COLLISION_POINTS]
        imgs = [evaluate_map(padded, pt) for pt in pts]
        padding[f"n={n}"] = {
            "determinant": str(det_n.constant_value()),
            "determinant_is_constant": det_n.is_constant(-2),
            "collision_preserved": len(set(imgs)) == 1,
            "image": [str(v) for v in imgs[0]],
        }

    audit = {
        "schema": SCHEMA,
        "id": "jacobian-0001",
        "checked_at": datetime.now(timezone.utc).date().isoformat(),
        "claim_boundary": CLAIM_BOUNDARY,
        "source": SOURCE,
        "map_degrees": [c.total_degree() for c in components],
        "map_term_counts": [len(c.terms) for c in components],
        "jacobian_determinant": {
            "is_constant": det.is_constant(),
            "value": str(det.constant_value()),
            "nonconstant_terms": sum(
                1 for e in det.terms if any(e)),
        },
        "collision": {
            "points": [[str(v) for v in pt]
                       for pt in COLLISION_POINTS],
            "images": [[str(v) for v in img] for img in images],
            "all_same_image": len(set(images)) == 1,
            "points_distinct": len(set(COLLISION_POINTS)) == 3,
        },
        "normalized_map": {
            "determinant_is_one": det_normalized.is_constant(1),
            "image": [str(v) for v in normalized_images[0]],
            "all_same_image": len(set(normalized_images)) == 1,
        },
        "identity_padding": padding,
        "cubic_fiber": cubic_fiber_identity(),
        "random_rational_crosscheck": random_point_crosscheck(),
        "tamper": tamper_check(),
        "not_checked": [
            "how the map was found (discovery process, prompting, "
            "prior drafts): reported_not_checked",
            "Lean 4 and Isabelle/HOL formalizations (reported, "
            "not re-run)",
            "Gallagher family and Speyer tangent-sweep explanation "
            "beyond source summaries",
            "full fiber classification / generic fiber degree 3 "
            "as a field-extension statement (cubic x-bound and "
            "explicit 3-point fiber checked here)",
            "the two-dimensional Jacobian conjecture (open; "
            "nothing here bears on it)",
        ],
    }
    audit["kill_criteria"] = evaluate_kill_criteria(audit)
    audit["passed"] = all(c["passed"]
                          for c in audit["kill_criteria"])
    return audit


def evaluate_kill_criteria(audit):
    checks = [
        ("determinant_identically_minus_two",
         audit["jacobian_determinant"]["is_constant"]
         and audit["jacobian_determinant"]["value"] == "-2"
         and audit["jacobian_determinant"]["nonconstant_terms"] == 0),
        ("three_distinct_points_one_image",
         audit["collision"]["all_same_image"]
         and audit["collision"]["points_distinct"]),
        ("normalized_determinant_one",
         audit["normalized_map"]["determinant_is_one"]
         and audit["normalized_map"]["all_same_image"]),
        ("padding_preserves_determinant_and_collision",
         all(v["determinant_is_constant"]
             and v["collision_preserved"]
             for v in audit["identity_padding"].values())),
        ("cubic_fiber_identity_exact",
         audit["cubic_fiber"]["identity_is_zero_polynomial"]),
        ("tamper_breaks_constancy",
         not audit["tamper"]["determinant_still_constant"]),
        ("random_rational_points_agree",
         audit["random_rational_crosscheck"]["all_minus_two"]),
    ]
    return [{"criterion": name, "passed": bool(ok)}
            for name, ok in checks]


def main() -> None:
    audit = build_audit()
    root = Path(__file__).resolve().parents[2]
    out = root / "evidence" / "jacobian-0001.audit.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(audit, indent=2) + "\n")
    print(f"passed: {audit['passed']}")
    print("det J(F) =", audit["jacobian_determinant"]["value"],
          "(constant, exact)")
    print("collision images:",
          audit["collision"]["images"])
    print(f"evidence written to {out}")


if __name__ == "__main__":
    main()
