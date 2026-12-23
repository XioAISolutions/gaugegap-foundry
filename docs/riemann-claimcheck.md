# ClaimCheck: Riemann Hypothesis formalisation — Alpoge / Claude / Lean (Nov 2026)

Source: Instagram reel DgKv_pGlb3B (@connordavis.ai, 2026-11-25).
Checked against the upstream repositories (lsernau/grh-lean,
tamnd/riemann-lean, mrubinst/grh-lean-compact-check), the Lean FRO /
Mathlib statement of 2026-11-21, and announcement coverage. This
document records verdicts and the one buildable core; it asserts no
claim beyond the cited sources.

## Verdicts

| # | Reel / announcement claim | Verdict |
|---|---|---|
| 1 | Seven hardest problems named in 2000, one settled in 26 years | Supported — the settled one is Poincaré (Perelman, 2003); the other six were open at the announcement |
| 2 | The Riemann Hypothesis has been open 167 years and governs how primes thin out | Supported — stated 1859; the zeros on the critical line govern the error term in the prime count |
| 3 | On 20 November, Alpoge, working with Claude, released a Lean formalisation: about 17 million lines, 175,187 files | Supported as a release event — primary note alpo.ge/remark.pdf; mirror tamnd/riemann-lean, source commit 9110120c; counts as reported at announcement, not re-measured here |
| 4 | A day later, the Lean team ran independent checks and said they have full confidence it is correct | Supported — Lean FRO + Mathlib joint statement, 2026-11-21; independent checks by Sutherland (MIT) and Rubinstein (Waterloo); compact check 2026-11-26: 794 modules, replay 794 of 794, six kernels accept |
| 5 | The write-up ran to 250,000 pages | Corrected — Alpoge said on 2026-11-23 that the figure was a joke |
| 6 | The Clay award goes with it | Not yet — the Institute lists the problem as active, not awarded; its rules need publication, a two-year scrutiny period and broad acceptance |
| 7 | The result covers the Generalised Riemann Hypothesis | Narrowed — the formalisation covers Dirichlet L-functions only, the first level; Dedekind zeta, Hecke L-functions and automorphic L-functions are not covered |
| 8 | No one understands it yet | Supported when observed on 2026-12-01 — the upstream README said machine checks only: no mathematician had read it through, and no paper accompanied it. Papers about the argument have appeared since, so this row is a dated record, not a current verdict (see "Since 2026-12-01") |
| 9 | A dissenting note (preprints.org 202611.2463) | Recorded, not hidden — non-peer-reviewed; argues a machine-checked derivation does not settle the hypothesis in the ordinary sense; contested, not resolved here |

## Since 2026-12-01

Row 8 records what the upstream README said on 2026-12-01. Papers about
the argument have been posted since, among them arXiv:2612.00887,
arXiv:2612.03144, arXiv:2612.04205 and arXiv:2612.09198 (W. D. Banks,
described in its abstract as expository). They were found by web search
on 2026-12-23, and only search-result summaries were seen. They are not
read, assessed or relied on here, and no other verdict depends on them.

## What is actually true

- The compact edition is a real, public artefact: lsernau/grh-lean,
  single commit 72fead10 (2026-11-25), two editions, about 76,000
  lines (compact) and about 300,000 lines (readable).
- Its first theorem is stated as Mathlib's RiemannHypothesis, and the
  independent check lists all five theorems with their Mathlib types.
- All five theorems depend only on propext, Classical.choice and
  Quot.sound, per the recorded `#print axioms` output.
- The compact check (Rubinstein, Waterloo, 2026-11-26) built 794
  modules, replayed 794 through the kernel with zero bad, and ran the
  comparator under six kernels, all accepting.
- The original archive is far larger than any one machine needs to
  touch: verify the compact rewrite, not the 17-million-line original.
- The reel's core is right, and its two big numbers need the
  corrections in rows 5 and 6 above.

## Buildable core registered from this check

`hypotheses/riemann-0001.yaml`, `src/gaugegap/riemann_check.py`,
`tests/test_riemann_check.py`, `evidence/riemann-0001.audit.json`:
pinned upstream records, parsers for the `#print axioms` output, the
comparator log and the module counters, the sorry policy (sorry by
design only in Challenge.lean), and the exact commands for a full Lean
run of the compact edition.

## How to repeat the check

Needs Lean v4.35.0 and Mathlib at
56a005855ea17e0b0958f73ec801ae140b0a1679, as pinned by the project.
Allow 1–2 hours on 12 cores with 24 GB for the build, and 64 GB with
a few hours for the comparator. GaugeGap formal/lean pins v4.11.0, so
this needs a separate toolchain.

```sh
git clone https://github.com/lsernau/grh-lean.git
cd grh-lean/grh-compact
lake exe cache get
lake build
lake env lean scripts/PrintAxioms.lean
lake comparator --paranoid --inadvisably-no-sandbox
```

Expected results, as recorded in the independent check of 2026-11-26:
794 modules, replay 794 of 794 with zero bad; each of the five
theorems depends only on propext, Classical.choice and Quot.sound;
all six kernels (Lean default, Lean paranoid, lean4lean, nanoda,
con-leche, con-ron) accept.

## Claim boundary

This packet records the checkability of a published Lean
formalisation. It does not claim the Clay Mathematics Institute
award, human understanding of the argument, or anything beyond the
listed records. It registers no new mathematics and settles no open
question. The full Lean run is not run here: in this sandbox Lean is
absent, so `evidence/riemann-0001.audit.json` records it as not_run,
and the local checks cover the recorded outputs only.

## Sources

- Alpoge, L. Remark. 2026-11-20. https://alpo.ge/remark.pdf
  (primary note; 4 pages).
- lsernau/grh-lean, README and grh-compact/README, head commit
  72fead102f663d5c7a407964a13dc0cf9d977207 (2026-11-25).
  https://github.com/lsernau/grh-lean
- Rubinstein, M. GRH Lean check: compact edition. 2026-11-26.
  https://github.com/mrubinst/grh-lean-compact-check
- Rubinstein, M. Alpoge/Claude GRH page (overview and check links).
  https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
- Lean Focused Research Organization and Mathlib Initiative, joint
  statement, 2026-11-21 (full confidence; paraphrased in this packet).
- tamnd/riemann-lean, source commit
  9110120cdc195ee8d2fb08d2adac8b1747912d8f (2026-11-20).
  https://github.com/tamnd/riemann-lean
- Dissenting note: preprints.org 202611.2463 (not peer-reviewed).
  https://www.preprints.org/manuscript/202611.2463
- Reel: https://www.instagram.com/reel/DgKv_pGlb3B/
  (@connordavis.ai, 2026-11-25).
