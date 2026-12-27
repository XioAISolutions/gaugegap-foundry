# ClaimCheck: Jacobian conjecture counterexample — Alpoge / Claude Fable 5 (Jul 2026)

Source trigger: Instagram reel by @omen_automations, 2026-12-22,
printing the formula below as a 2026 result that broke an
87-year-old conjecture. Checked against the exact arithmetic run
in this packet and against the sources cited at the end. This
document asserts no claim beyond those sources and the checks run
here.

The map, F: C^3 -> C^3:

    P = (1+xy)^3 z + y^2 (1+xy)(4+3xy)
    Q = y + 3x(1+xy)^2 z + 3xy^2 (4+3xy)
    R = 2x - 3x^2 y - x^3 z

Component degrees 7, 6, 4; term counts 7, 6, 3. The Jacobian
conjecture asked whether a polynomial map C^n -> C^n whose
Jacobian determinant is a nonzero constant must have a polynomial
inverse. It is associated with Keller (1939); the plane case was
stated earlier by Kraus (1884) with a flawed argument; it is
problem 16 on Smale's 1998 list.

## Verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Reel: "this year, an AI found a formula that broke an 87-year-old math conjecture", formula printed on screen, credited "Claude Fable 5 with L. Alpoge, 2026" | Supported in substance — the printed formula is exactly the map checked here; 1939 to 2026 is 87 years; attribution matches Alpoge's own credit. "An AI found" compresses a discovery process that is not public in auditable detail (row 3) |
| 2 | The map is a counterexample in dimension 3 | Checked exactly here — det J(F) is identically -2 by symbolic computation over Fraction, and (0,0,-1/4), (1,-3/2,13/2), (-1,3/2,13/2) all map to (-1/4,0,0). Nonzero constant determinant plus non-injectivity is the whole certificate; no inverse of any kind exists |
| 3 | Attribution: announced by Levent Alpoge 2026-07-19/20, credited to Claude Fable 5, question posed by Akhil Mathew | Reported, not checked — consistent across Tao's digestion, the Isabelle/HOL entry abstract, and Gao's paper; how the map was actually found (prompting, search, prior drafts) is not public in a form this packet can audit, and later priority discussion exists in sources. The arithmetic does not depend on any of it |
| 4 | Counterexamples in every dimension n >= 3 | Checked for the padding step here — identity padding to n=4 and n=5 keeps det identically -2 and preserves the collision exactly; the same block-diagonal argument is dimension-general. Gallagher's infinite family (2026-07-20, geometric degree d for every d >= 3) is reported from Gao's summary, not re-derived |
| 5 | The two-dimensional case is still open | Supported by every source read — Tao, Wikipedia, MathWorld, Gao, and the Isabelle entry all state the plane case remains open; nothing in this packet bears on it |
| 6 | Formally verified in Lean and Isabelle/HOL | Reported, not re-run — an Isabelle/HOL Archive of Formal Proofs entry by Ramos, Hulak and de Queiroz (entered July 2026; PDF version dated 2026-12-22) and Lean 4 formalizations are described in sources with the same determinant, collision, normalization and padding scope as this packet. This packet is an independent exact-arithmetic check, not a kernel check |
| 7 | Geometric explanation exists (Speyer, tangent sweep) | Reported — Speyer's 2026-07-23 exposition and Gao's arXiv paper describe sweeping tangent lines of a plane curve, conjugated by monomial maps so the Jacobian factor cancels; injectivity fails through preimages escaping to infinity. Recorded from summaries; the geometry is not re-derived here |
| 8 | The map is generically 3-to-1 | Partly checked — this packet verifies a cubic identity every preimage x-coordinate must satisfy (below) and exhibits an explicit 3-point fiber; generic fiber degree 3 as a field-extension statement is reported in sources, not re-derived in full |

## What is actually true

- The certificate is tiny and total. A degree-7 map could a
  priori have a Jacobian determinant of degree up to 18; symbolic
  expansion over exact rationals collapses it to the constant -2
  with zero nonconstant terms. Three rational points then kill
  injectivity. Anyone can re-run this in milliseconds; that is
  the opposite end of the spectrum from riemann-0001, where the
  same announcer's result rests on a formalization far too large
  to re-run in this sandbox and the packet can only record
  checkability.
- Normalization is cosmetic: (-P/2, Q, R) has determinant
  identically 1 and collision image (1/8, 0, 0), checked exactly.
  The conjecture's hypothesis only needs a nonzero constant.
- The fiber structure has an exact shadow. For a target
  (p,q,r) = F(x,y,z), substitution verifies the polynomial
  identity A x^3 + (4-3qr) x - 2r = 0 with
  A = 27p^2r^2 - 18pqr + 16p + q^3r - q^2. At the collision
  target (-1/4,0,0) this is -4x^3 + 4x = 0, roots x = 0, 1, -1 —
  exactly the collision points' x-coordinates. So distinct
  x-coordinates in a fiber are bounded by a cubic; the reported
  generic 3-to-1 behaviour is consistent with that bound, and
  the full fiber classification is recorded as reported.
- The check can tell the map from a perturbation: P -> P + xyz
  makes the determinant nonconstant (12 terms), and 200 seeded
  random rational points all evaluate the Jacobian determinant
  to exactly -2, agreeing with the symbolic result.
- What fell is the general statement for n >= 3. The plane case
  (n = 2) — the original Kraus/Keller form, and the case with
  the longest partial-result history — remains open, and
  dimension-raising tricks that settle higher cases do not
  transfer down to it.

## Limits

- Exact check of this one explicit map. It says nothing about
  dimension 2, nothing about how the map was found, and it is
  not a proof-assistant kernel check.
- Lean and Isabelle/HOL formalizations, Gallagher's family, and
  Speyer's tangent-sweep explanation are recorded from source
  summaries, not read in full or re-run: reported_not_checked
  beyond the cited abstracts and introductions.
- Generic fiber degree 3 is reported; this packet checks the
  cubic x-coordinate identity and one explicit 3-point fiber.

## Sources

- T. Tao, "A digestion of the Jacobian conjecture
  counterexample", 2026-07-21 — states the map, det = -2, the
  three collision points, n = 2 open. Reproduced at
  https://nmonson1.github.io/guide-to-jacobian-conjecture/start/tao-digestion/
- S. Gao, "Counterexamples to the Jacobian conjecture in
  dimensions greater than two", arXiv:2608.00222 (2026-07-30,
  rev. 2026-11-04) — Alpoge 2026-07-19, Gallagher family
  2026-07-20, Speyer tangent sweep 2026-07-23, Keller 1939.
  https://arxiv.org/abs/2608.00222
- A. F. Ramos, D. B. Hulak, R. J. G. B. de Queiroz, "Formal
  Verification of an Explicit Counterexample to the Jacobian
  Conjecture", Isabelle/HOL AFP entry (July 2026; PDF dated
  2026-12-22) — determinant -2, three-point fiber, determinant-1
  normalization, identity padding, no claim on dimension 2.
  https://devel.isa-afp.org/browser_info/current/AFP/Jacobian_Counterexample/outline.pdf
- Wikipedia, "Jacobian conjecture" — Keller 1939, Kraus 1884,
  Smale problem 16, n = 2 the only unresolved case.
  https://en.wikipedia.org/wiki/Jacobian_conjecture
- Wolfram MathWorld, "Jacobian Conjecture" — plane case open,
  Smale problem 16. https://mathworld.wolfram.com/JacobianConjecture.html
