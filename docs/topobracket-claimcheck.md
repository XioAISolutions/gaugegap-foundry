# ClaimCheck: topology-optimized PLA bracket — @omen_automations (Dec 2026)

Source: @omen_automations reel of 2026-12-22, caption and
transcript as saved in the commissioning workspace. The reel
reports four roughly 317 g PLA brackets with simulated failure
loads: flat 88 kg, lattice 255 kg, classic rib 737 kg (then it
buckles), AI topology-optimized shape 1,610 kg. The creator
discloses the loads are simulated, not measured, with solid PLA
at 50 MPa and load spread evenly, and that a real print would
likely hold less. The caption states Claude wrote the optimizer
(simulate, delete what carries nothing, move material to the
weakest spot, repeat; attempt 9 won) and correctly calls
topology optimization a known engineering method.

The creator's geometry, mesh, boundary conditions and failure
criterion were not published, so the reel loads are recorded as
reported_not_checked. This packet checks the arithmetic, runs
an independent 2D SIMP toy at equal mass, applies stated
printed-PLA derating scenarios, and sanity-checks the rib
buckling mode. It does not reproduce the creator's simulation
and does not measure a printed part.

## Verdicts

| # | Reel claim | Verdict |
|---|---|---|
| 1 | 317 g of plastic can hold a car; AI shape 1,610 kg | Reported, not checked — simulated load for an unpublished geometry. Arithmetic around it checks out (below); a real print derates to roughly 490–1,230 kg in this packet's scenarios |
| 2 | "18x stronger, same plastic, same weight" | True against the flat baseline only: 1610/88 = 18.3x. Against the engineer-drawn rib it is 1610/737 = 2.18x, and against the lattice 6.31x. The flat bracket is a strawman baseline; 2.2x over a ribbed design is the honest headline |
| 3 | Ordering flat < lattice < rib < optimized | Directionally consistent with mechanics and with this packet's toy (below). A lattice spreads material into thin walls that bend; Gibson–Ashby scaling makes bending-dominated lattices lose stiffness quadratically with relative density, while material placed on load paths keeps linear scaling |
| 4 | Classic rib fails by buckling at 737 kg | Plausible mode. Classical plate buckling for a 3 mm rib of 60 mm width in PLA (E = 3.4 GPa) gives about 32 MPa, below the 50 MPa material strength; ribs thinner than about 0.063 of their width buckle first in that model. Rib dimensions were not published, so this is a plausibility check, not a reproduction |
| 5 | Topology optimization as described (simulate, delete, move material, iterate) | Supported as a description of the method — and the method is from 1988, not an AI invention. Bendsøe and Kikuchi introduced homogenization-based topology optimization in 1988; SIMP (density penalization) followed from Bendsøe in 1989 and is the standard formulation since |
| 6 | Claude wrote the optimizer; attempt 9 won | Creator statement, reported_not_checked. Plausible in kind: a SIMP loop is a few hundred lines (this packet's toy is pure Python, no libraries), well inside current LLM coding ability. Attempts 1–8 and the exact objective (compliance? stress? failure load?) were not published |
| 7 | Solid PLA at 50 MPa as the material model | Reasonable as a bulk value: published PLA tensile strength is typically 47–70 MPa with modulus 3.3–3.6 GPa. It is not a printed-part value: printed PLA is anisotropic and void-bearing (derating below) |
| 8 | "All loads are simulated, not measured. A real print would likely hold less" | Disclosure credited — this is the sentence that separates the reel from pure hype, and it is correct in direction and, per the derating scenarios, probably understated in size |

## What the arithmetic says

- Ratios: AI/flat 18.30x, AI/lattice 6.31x, AI/rib 2.18x,
  rib/flat 8.38x, lattice/flat 2.90x.
- Strength-to-weight at 317 g: flat 0.28 kg/g, lattice
  0.80 kg/g, rib 2.32 kg/g, AI shape 5.08 kg/g — the reported
  AI load is about 5,079 times the bracket's own weight. That
  is a simulated, evenly-spread, solid-material number; treat
  the last digits as theatre.
- Literature context: published topology-optimization bracket
  studies usually report mass reduction at held performance
  (for example about 32.5% mass reduction with 12.2% lower peak
  stress on an aircraft bracket; 40–60% weight reduction at
  maintained strength in GE-bracket work) rather than
  multi-fold failure-load gains at equal mass. Multi-fold gains
  appear when the baseline is a poor load path — which a flat
  plate in bending is. The reel's 2.18x over the rib sits at
  the optimistic end of plausible; the 18.3x says more about
  the flat baseline than about the optimizer.

## What the independent toy says

A 2D SIMP cantilever (24x12 Q4 elements, left edge clamped,
unit tip load, volume fraction 0.4, 30 iterations, pure-Python
FEM solver checked against the Euler–Bernoulli tip deflection
within 1.3%) minimizes linear-elastic compliance at equal mass:

| Design (equal mass) | Compliance | Stiffness vs SIMP |
|---|---|---|
| Flat strip | 746.2 | SIMP 6.09x stiffer |
| Lattice grid | 369.6 | SIMP 3.02x stiffer |
| Rib-like (chords + posts + X diagonals) | 358.5 | SIMP 2.93x stiffer |
| Uniform density 0.4 | 606.2 | SIMP 4.95x stiffer (penalization caveat in evidence) |
| SIMP optimized | 122.5 | — |

The ordering matches the reel's ordering, and the optimized
shape is the familiar truss-like load-path layout. Compliance
is stiffness under one linear load case, not a failure load:
stress concentration, buckling, layer adhesion and defects
decide real failure, and none are in the toy. The toy supports
"material redistribution buys a few-fold stiffness at equal
mass against hand-drawn baselines"; it does not support any
specific kilogram figure for the creator's bracket.

## What a real print would likely hold

Scenario factors applied to the reported 1,610 kg (assumptions
anchored to published printed-PLA data, stated in the checker):

| Scenario | Layer/orientation | Voids/infill | Concentration/defects | Combined | Load |
|---|---|---|---|---|---|
| Best-case print | 0.90 | 1.00 | 0.85 | 0.765 | 1,232 kg |
| Typical print | 0.75 | 0.85 | 0.75 | 0.478 | 770 kg |
| Poor print | 0.62 | 0.75 | 0.65 | 0.302 | 487 kg |

Anchors: one 2026 FDM study found upright PLA specimens lost
37.9% of tensile strength to interlayer separation versus
laid orientation (factor 0.62); a manufacturer datasheet puts
PLA bending strength across layers at 89% of in-plane (0.89);
raising infill from 40% to 80% raised tensile strength about
35% in cited work, so anything short of fully solid pays a
void penalty; fully solid flat/on-edge printed PLA has been
measured near 56 MPa, close to the 50 MPa bulk assumption, so
the best case is not fantasy if orientation cooperates. Note
the derating applies to the optimized shape's thin members at
least as much as to the baselines — thin optimized features
are exactly where layer adhesion and minimum-wall effects
bite — so the real-print ratio against a printed rib would
likely shrink below the simulated 2.18x, not just the absolute
load. That last step is reasoning, not a measurement.

## What a real test would need

Print all four shapes in the same orientation, fully solid,
same filament batch; weigh each; load through the same fixture
the simulation assumed, spread the same way; record
load-displacement to failure for at least three samples each;
report failure mode per sample (layer separation, buckling,
material fracture). Until then, 1,610 kg is a simulation
output with an honest label, and 88/255/737 kg are simulation
outputs for baselines whose geometry only the creator has.

## Limits of this packet

- 2D, linear-elastic, single load case, compliance objective.
  The creator's problem is 3D and (apparently) failure-load
  based. Different objective, different shape, different
  numbers.
- Derating factors are scenario assumptions with published
  anchors, not measurements of this part, filament or printer.
- Buckling estimate uses illustrative rib dimensions and a
  classical plate formula; real ribs have free edges, fillets
  and eccentric load.
- Optimizer authorship and attempt history are creator
  statements recorded as reported_not_checked.

## Sources

- Bendsøe and Kikuchi 1988, homogenization topology
  optimization; SIMP from Bendsøe 1989 — reviewed in Wu,
  Sigmund and Groen 2021: https://pure.tudelft.nl/ws/portalfiles/portal/88744163/Wu2021_Article_TopologyOptimizationOfMulti_sc.pdf
- Aircraft bracket SIMP study, 32.5% mass reduction, 12.2%
  lower von Mises stress: https://dergipark.Org.tr/en/download/article-file/5365001
- GE engine bracket topology optimization, 44–60% weight
  reduction at maintained strength: https://imece.secure-platform.com:443/a/solicitations/261/sessiongallery/21079/application/166954
- Printed PLA anisotropy, upright specimens losing 37.9% of
  tensile strength to interlayer separation; infill 40% to
  80% raising tensile strength about 35%:
  https://mdpi-res.com/d_attachment/jmmp/jmmp-10-00402/article_deploy/jmmp-10-00402.pdf?version=1791025773
- Printed PLA near 56 MPa at 100% infill, flat/on-edge:
  https://www.academia.edu/169827358/Anisotropic_Tensile_Properties_of_Polylactic_Acid_Material_at_Different_3D_Printing_Conditions
- PLA bending strength across layers at 89% of in-plane
  (manufacturer datasheet summary):
  https://www.imeca3d.com/post/why-3d-printed-parts-break-between-layers
- Bulk PLA tensile strength 47–70 MPa, modulus 3.3–3.6 GPa:
  https://hub.qmplus.qmul.ac.uk/artefact/file/download.php?file=611954&view=209425&title=PLA.pdf
- Gibson–Ashby lattice scaling, bending- versus
  stretching-dominated: https://geometry.notarobot-eng.com/
