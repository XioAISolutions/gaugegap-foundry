# ClaimCheck: Hadwiger covering in three dimensions — Aiger / Har-Peled / Zuzic (Nov 2026)

Source: Google Research LinkedIn post of about 2026-11-30.
Checked against the paper record (arXiv:2611.32334, v3 2026-11-27)
and against finite geometry run in this packet. This document
records verdicts and the one buildable core; it asserts no claim
beyond the cited sources and the sampled checks.

## Verdicts

| # | Post / paper claim | Verdict |
|---|---|---|
| 1 | The 3D Hadwiger covering question stood open for about 70 years | Supported as reported — the covering question for 3D convex bodies dates to the 1950s; the paper is the first answer at eight for every body |
| 2 | The answer is always eight: every 3D convex body is covered by eight smaller positive homothetic copies | Supported as the paper's result — arXiv:2611.32334 (Aiger, Har-Peled, Zuzic, v3 2026-11-27); this packet checks sampled points on four bodies only and does not re-derive the result |
| 3 | Equivalently, eight illumination directions always suffice | Supported — the covering/illumination equivalence is standard; this packet uses the illumination form throughout |
| 4 | Two opposite directions illuminate everything except the shadow boundary; a short shadow boundary (Delta-length < 12) splits into six arcs of Delta-length < 2, giving 6 + 2 = 8 | Supported as the paper's proof sketch — the bound uses John's position, mean width < 3 and the Cauchy perimeter formula; none of those steps is reproduced here, and the length measured here is a Euclidean proxy in a fixed normalisation, not Delta-length |
| 5 | The proof idea was found by an experimental Gemini 4 Carbon harness with minimal human steering, and humans verified the mathematics and prepared the presentation | Supported as disclosed — stated in the paper and the post; taken as a workflow record, not independently checked here |
| 6 | Formal verification in Lean 4 was produced by an agentic Gemini 4 Carbon harness | Recorded as reported — the Lean formalisation is not re-run in this packet; `evidence/hadwiger-0001.audit.json` lists it under not_checked |
| 7 | Eight directions suffice on the cube, sphere, ellipsoid and octahedron sampled here, and the cube needs all eight | Supported by the finite checks in this packet — greedy cover over a fixed candidate pool, zero sampled points uncovered; each candidate direction lights at most one cube corner sample, so seven directions leave a corner dark |
| 8 | The naive 2+6 sketch (axis pair plus one inward direction per equal shadow arc) already does the job | Not supported in finite form — it leaves sampled points dark on the cube (2 of 770) and the octahedron (4 of 482); the paper's choice of axis and arc directions is doing real work, and the shortfall is recorded rather than hidden |

## What is actually true

- The result is a short, classical-geometry argument, which is what
  makes a finite companion packet possible at all: illumination,
  shadow boundary, six arcs. The quantities have finite shadows
  that can be computed on named bodies.
- On the four bodies sampled here, at most eight directions cover
  every sampled boundary point, and the cube uses exactly eight.
  The cube is the extremal body for the number eight, and the
  corner count shows why in finite form.
- The shortest shadow-boundary proxy found over the axis pool is
  under 12 on all four bodies, with six equal arcs each under 2:
  sphere about 6.283 (the equator, 2*pi), cube about 8.485 (the
  midpoint hexagon, 6*sqrt(2)), ellipsoid about 3.656, octahedron
  about 2.800. These are Euclidean lengths in each body's given
  normalisation. The paper's Delta-length is defined relative to
  John's position, so the numbers are a proxy with the same shape,
  not the paper's quantity.
- A sampled cover can use fewer directions than the continuous
  body needs: the sphere and ellipsoid samples are covered by
  three directions here, which the continuous sphere is not.
  Counts below eight are sampling artefacts and are recorded as
  found; the registered check is at most eight.
- Sampled points are not a proof for all convex bodies. The gap
  between four sampled bodies and every convex body is exactly
  where the paper's argument lives (John's position, mean width,
  Cauchy perimeter, limiting steps), and this packet does not
  cross it.

## How this differs from the Riemann packet

`riemann-0001` registers the checkability of an artefact too large
to re-run in this sandbox: it pins upstream records, parses
recorded machine-check outputs, and records the full Lean run as
not_run. This packet is the opposite shape. The mathematics is
short enough that a finite core runs here directly — sampled
illumination covers and shadow-boundary lengths are computed, not
transcribed — while the part that cannot run here is the
generality: all convex bodies, the Delta-length normalisation,
and the paper's Lean formalisation. Together the two packets mark
the two ends of what GaugeGap can check: records about a machine
check, and finite geometry with an explicit sampling boundary.

## Buildable core registered from this check

`hypotheses/hadwiger-0001.yaml`, `src/gaugegap/hadwiger_check.py`,
`tests/test_hadwiger_check.py`, `evidence/hadwiger-0001.audit.json`:
deterministic boundary sampling for the four bodies (face, edge and
corner samples carry all active outward normals), a greedy
set-cover illumination check over a fixed candidate pool, the cube
corner lower bound, shadow-boundary length proxies (exact ellipse
for sphere and ellipsoid, straddling-edge midpoint loop for the
polytopes) with a six-arc split, and the naive 2+6 sketch reported
with its uncovered count as found.

## How to repeat the check

Pure Python standard library; no downloads, no Lean.

```sh
python3 src/gaugegap/hadwiger_check.py
python3 -m pytest tests/test_hadwiger_check.py -q
```

Expected results, as recorded in
`evidence/hadwiger-0001.audit.json`: greedy cover uses 8 directions
on the cube, 3 on the sphere samples, 3 on the ellipsoid samples
and 6 on the octahedron, with zero sampled points uncovered;
shadow proxies about 8.485 (cube), 6.283 (sphere), 3.656
(ellipsoid) and 2.800 (octahedron), each under 12 with six arcs
each under 2; naive 2+6 leaves 2 cube and 4 octahedron sampled
points dark.

## Claim boundary

Finite sampled checks on four named bodies only. Sampled points
are not a proof for all convex bodies, the shadow-boundary length
is a Euclidean proxy in a fixed normalisation and not the paper's
Delta-length, and nothing here re-runs the paper's Lean
formalisation or registers new mathematics.

## Sources

- Aiger, D., Har-Peled, S., Zuzic, G. Hadwiger's Covering
  Conjecture in Three Dimensions. arXiv:2611.32334, v3 2026-11-27.
  https://arxiv.org/abs/2611.32334
- Google Research LinkedIn post, about 2026-11-30 (AI workflow
  disclosure and result announcement, as recorded 2026-12-01).
- Companion packet: hypotheses/riemann-0001.yaml and
  docs/riemann-claimcheck.md in this repository (checkability
  records for a Lean formalisation; the contrast case above).
