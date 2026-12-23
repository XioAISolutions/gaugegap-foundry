# ClaimCheck: Ariadne discrete tokenization — Lingsch / Mousavi / De Lorenzis / Mishra (Dec 2026)

Source: Daniel Vikulov LinkedIn post of 2026-12-17, as relayed in
the commissioning note. Checked against the arXiv abstract
(arXiv:2612.19893v1, submitted 2026-12-12, read 2026-12-18) and
against finite arithmetic and a synthetic baseline run in this
packet. The full PDF text was not retrieved in this sandbox, so
numbers that appear only in the post are recorded as
reported_not_checked. This document asserts no claim beyond the
cited sources and the checks run here.

## Verdicts

| # | Post / paper claim | Verdict |
|---|---|---|
| 1 | This is the "Attention moment" for physical simulation: one discrete vocabulary for fields and geometries on arbitrary domains | Partly supported, hype trimmed — the abstract supports one shared vocabulary across grids, meshes and point clouds from many solvers; "Attention moment" is the post's framing, not a result, and a tokenizer is the representation layer, not the downstream model |
| 2 | Patches refined by point density, each patch a 23-bit token, decoded as a neural field queryable inside the patch | Supported as stated in the abstract |
| 3 | The 23 bits split as 13 bits local pattern plus 10 bits amplitude | Reported, not checked — the split is in the post's summary; the abstract states 23 bits total and does not give the split. The arithmetic in this packet uses the split as a stated assumption |
| 4 | Surface geometry represented as the zero level set of a signed distance function | Supported as stated in the abstract |
| 5 | One model trained jointly on 22 datasets (2D, 3D, surface fields, 3 shape datasets) | Supported as stated in the abstract |
| 6 | Beats CNN tokenizers on 9 of 11 grid datasets and transformer tokenizers on 26 of 29 PDE datasets | Supported as the abstract's own comparison; the underlying tables were not re-run or read here, so this is the authors' reported result, not an independent check |
| 7 | Competitive alternative to implicit neural representations, encoding 20x to 8,000x faster, one vocabulary instead of one network per sample | Supported as stated in the abstract; the width of the speed range (20x to 8,000x) means the headline depends heavily on which baseline and sample size is picked |
| 8 | Car example: 4 simulated cars, pressure plus wall shear stress, 2.2x compression with raw 32-bit coordinates kept, 25.4x including metadata when geometry is encoded too, 4.34 percent relative L1 error | Reported, not checked — none of these numbers appears in the abstract text read here. What this packet does check is that the two ratios are arithmetically consistent with each other under stated assumptions (see below) |
| 9 | Next-token prediction of new simulations, language-model style, on these tokens | Not demonstrated in the abstract — tokens are framed as storage and as representations for downstream learning; a trained generative model predicting new simulation states is future work, and any post language implying it exists today is ahead of the paper |
| 10 | Code and weights are public | Recorded as listed in the submission comments; not downloaded or run in this packet |

## What is actually true

- The accounting gap is real and it is the whole compression
  story. With F fields per point and 3 coordinates kept raw in
  float32, compression is capped at (3+F)/3 however large the
  patches grow: 1.33x at F=1, 1.67x at F=2, 2.33x at F=4.
  Coordinates are 75, 60 and 43 percent of the raw bytes in
  those three cases. Tokenizing fields alone cannot beat the
  cap; every ratio above it is a claim about geometry living
  inside the token budget.
- The reported car ratios fit that formula cleanly. Assuming
  F=4 (pressure plus a 3-component wall-shear-stress vector) and
  one 23-bit token per field per patch, a 2.2x coordinates-raw
  ratio lands at about 15.8 points per patch. At 16 points per
  patch the geometry-encoded ratio with zero metadata would be
  about 39x; the reported 25.4x implies about 47 bits per patch
  beyond the four field tokens. Those bits have to pay for the
  geometry as well as the metadata (patch location, scale, tree
  structure): if geometry takes one 23-bit token per patch, as
  the SDF channel does in the toy baseline below, about 24 bits
  are left for metadata, and the zero-metadata ratio is about 31x,
  not 39x. So the 2.2x-to-25.4x jump is the coordinates, and the
  39x-to-25.4x difference is geometry plus metadata. Both numbers
  can be honest; neither means anything without stating which
  side of that line it sits on.
- Metadata sensitivity is steep at small patch sizes. At
  16 points per patch and F=4, geometry-encoded compression
  falls from about 39x at zero metadata bits to about 23x at
  64 metadata bits and about 10x at 256. Any comparison against
  classical codecs "at identical bit rates" (the abstract's
  geometry claim) is only as clean as the metadata both sides
  were charged.
- The synthetic toy baseline in this packet (64x64 grid, 4x4
  patches, 64-entry pattern codebook clustered from a separate
  synthetic ensemble, 10-bit amplitude) reconstructs a smooth
  field at 4.8 percent relative L1 and an SDF channel at
  2.6 percent, at 1.453 bits per point per channel with each
  channel's amplitude range charged, against 28.1 and
  26.2 percent for scalar quantization at 2 bits per point plus
  the same range. That is the expected direction for any patch
  codebook on smooth data. It exercises 6 of the reported 13 pattern
  bits, on a grid where coordinates are implicit, and it says
  nothing about Ariadne's accuracy on solver data — it exists
  so the packet contains one runnable rate-versus-error point
  instead of only transcribed numbers.
- The SDF channel was easier than the smooth field in the toy
  test, because a distance field is locally near-linear and its
  normalized patterns repeat. A car surface with sharp features
  need not behave that way; the toy result must not be read as
  geometry being the easy part in general.

## How this differs from the earlier packets

`riemann-0001` registers the checkability of an artefact too
large to re-run in this sandbox: pinned records and parsed
machine-check reports. `hadwiger-0001` runs finite geometry on
four named bodies, with a sampling boundary where the general
argument lives. This packet is a third shape: an accounting
audit. The artefact (a trained tokenizer) cannot run here, and
there is no finite core of the result to recompute, but the
headline numbers are ratios, and ratios have formulas. The
packet's contribution is making the formula explicit — ceiling,
patch size, metadata — so a reader can tell which accounting
mode any future Ariadne number is quoted in, plus one synthetic
rate-versus-error point built from scratch.

## Buildable core registered from this check

`hypotheses/ariadne-0001.yaml`, `src/gaugegap/ariadne_check.py`,
`tests/test_ariadne_check.py`, `evidence/ariadne-0001.audit.json`:
token-budget and vocabulary arithmetic, compression ratio as a
function of points per patch, fields per point, accounting mode
and metadata bits, the car-style consistency scenario, and a
deterministic synthetic patch baseline (Lloyd-clustered pattern
codebook trained off the test field, 10-bit amplitude
quantization, scalar-quantization brackets) with relative L1
errors recorded as found.

## How to repeat the check

Pure Python standard library; no downloads, no weights.

```sh
python3 src/gaugegap/ariadne_check.py
python3 -m pytest tests/test_ariadne_check.py -q
```

Expected results, as recorded in
`evidence/ariadne-0001.audit.json`: coordinates-raw ceilings
1.33x / 1.67x / 2.33x at 1 / 2 / 4 fields; car-style scenario
2.2x at about 15.8 points per patch with about 47 implied
bits beyond the field tokens at 25.4x; toy patch relative L1 about 0.048
(smooth field) and 0.026 (SDF) against scalar 2-bit errors
above 0.25 on both channels.

## Claim boundary

Finite token-budget arithmetic and a synthetic toy baseline
only; nothing here runs Ariadne, checks its benchmarks, or
registers a tokenizer, and paper numbers not read in the arXiv
abstract are recorded as reported_not_checked.

## Sources

- Lingsch, L., Mousavi, S., De Lorenzis, L., Mishra, S.
  Ariadne: Discrete Tokenization for the Physical Sciences on
  Arbitrary Domains. arXiv:2612.19893v1, submitted 2026-12-12.
  https://arxiv.org/abs/2612.19893v1
- Daniel Vikulov LinkedIn post, 2026-12-17, as relayed in the
  commissioning note (13+10 split and car example numbers;
  recorded as reported_not_checked).
- Companion packets: hypotheses/riemann-0001.yaml and
  hypotheses/hadwiger-0001.yaml in this repository (the two
  contrast cases above).
