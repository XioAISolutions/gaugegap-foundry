# 🔬 GaugeGap Foundry

> **Verification-first AI-for-science infrastructure for finite, reproducible, theorem-adjacent experiments.**

<p align="center">
  <img src="figures/foundry-experience/preview.svg" alt="GaugeGap Foundry Experience and Experiment" width="820"/>
  <br/>
  <em>Finite data becomes an audiovisual experience; every scene opens back into equations, diagnostics, provenance, and explicit claim boundaries.</em>
</p>

<p align="center">
  <a href="#%EF%B8%8F-foundry-experience--experience--experiment">Foundry Experience</a> ·
  <a href="#-lagrangian-forge--from-symmetry-to-matter">Lagrangian Forge</a> ·
  <a href="#anomaly-forge">Anomaly Forge</a> ·
  <a href="#search-forge">Search Forge</a> ·
  <a href="#counterexample-forge">Counterexample Forge</a> ·
  <a href="#hadamard-forge">Hadamard Forge</a> ·
  <a href="#infogap">InfoGap</a> ·
  <a href="#-attractor-forge--nonlinear-dynamics-you-can-inspect">Attractor Forge</a> ·
  <a href="#-the-web-of-physical-limits">Physical limits</a> ·
  <a href="#-the-web-of-inference-traps">Inference traps</a> ·
  <a href="#%EF%B8%8F-gaugegap-track--finite-gauge-system-benchmarks">Gauge systems</a> ·
  <a href="#-curverank-track--riemann-adjacent-spectral-screening">Spectral screening</a> ·
  <a href="#netgap">NetGap</a> ·
  <a href="#-lean-forge--the-machine-checked-layer">Lean forge</a> ·
  <a href="#-the-certified-gap--one-formula-for-every-certificate">Certified gap</a> ·
  <a href="#-run-the-foundry">Run the Foundry</a>
</p>

<p align="center">
  <img alt="CI" src="https://github.com/XioAISolutions/gaugegap-foundry/actions/workflows/ci.yml/badge.svg"/>
  <img alt="Python" src="https://img.shields.io/badge/python-3.10%2B-blue?logo=python&logoColor=white"/>
  <img alt="License" src="https://img.shields.io/badge/license-Apache--2.0-green"/>
  <img alt="Claim boundary" src="https://img.shields.io/badge/claim--boundary-hard%20gate-success"/>
  <img alt="Reproducible" src="https://img.shields.io/badge/results-hashed%20%26%20reproducible-blueviolet"/>
  <img alt="Quantum" src="https://img.shields.io/badge/quantum-optional%20providers-6929c4"/>
</p>

<p align="center">
  <a href="https://xioaisolutions.github.io/gaugegap-foundry/foundry-experience/"><strong>▶ Live playground — open the Foundry Experience in your browser</strong></a>
</p>

<p align="center">
  Companion site — the same claim-boundary discipline applied to text and to a live simulation:<br/>
  <a href="https://www.brainsnn.com/evidence?utm_source=github&utm_medium=readme&utm_campaign=gaugegap-foundry">what the BrainSNN detector scores on text it has never seen</a> ·
  <a href="https://www.brainsnn.com/lab?utm_source=github&utm_medium=readme&utm_campaign=gaugegap-foundry">build a spiking circuit in a falling-sand grid</a>
</p>

---

**New here? Follow [START_HERE.md](START_HERE.md) for a 5-minute install and first run with no quantum-hardware account.**

## 🎯 What this repository is

GaugeGap Foundry is a single laboratory for several kinds of finite scientific experiments:

- **Foundry Experience** — a dependency-free audiovisual interface with separate immersion and apparatus modes.
- **Lagrangian Forge** — an audited Standard Model field, sector, interaction, and tree-level mass atlas.
- **Anomaly Forge** — exact rational charge-consistency tests, a hypercharge solver, and a live anomaly-free surface.
- **Search Forge** — certified Dijkstra/A* paths, scientific search spaces, and symbolic null controls.
- **Counterexample Forge** — exact falsification witnesses, structured coefficient reconstruction, fail-closed gates, and hashed proofpacks.
- **Hadamard Forge** — exact integer existence witnesses: `H·Hᵀ = nI` over the integers, a bounded Williamson search that rediscovers quadruples it was never given, and a hole-free Coq certificate for the arithmetic the verifier runs.
- **InfoGap** — an exact finite realization of the quantum no-hiding theorem with a discharged Coq certificate.
- **UQT Forge** — UQT-inspired finite algebra known-answer tasks with reversible and irreversible controls.
- **Compactification Forge** — finite hidden-dimension toy spectra for KK/winding-mode explanations.
- **Perception Forge** — finite fitness-interface simulations inspired by Hoffman's perception work, with explicit resource-budget controls.
- **Radical Pair Forge** — the spin-chemistry core of the magnetoreception hypothesis: singlet-yield anisotropy over field direction, with an isotropic-hyperfine null control and an exact polarity degeneracy.
- **GaugeGap** — finite lattice-gauge benchmarks from Z₂ through bounded SU(3) scaffolds.
- **FlowGap** — finite PDE surrogates and nonlinear systems, including Rössler, Lorenz, and Thomas dynamics.
- **CurveRank** — certified screening of finite operator truncations against zeta-zero-inspired targets.
- **Superformula** — parametric Gielis depth conditioning: formula → z-buffer depth map → FLUX stills → Wan drift loops, with example artifacts ([`superformula/`](superformula/README.md)).
- **NetGap** — the exact unitary core of a photonic quantum switch: non-blocking routing, encoding conversion, and certified coherence preservation.
- **Physical limits** — familiar physics claims reduced to their exact, bounded computational core.
- **Spectra and Verdict DSLs** — small languages where certification and evidence are part of program semantics.
- **Lean forge** — 44 Lean 4 + Mathlib nodes across five tracks, verified by the kernel in CI, with an exact Python mirror of every statement.

> ⚠️ **Claim boundary:** this repository does **not** claim a solution to any Millennium Prize problem. A finite numerical experiment, a formal inequality, a symbolic catalog, and a continuum theorem are different achievements and are labelled separately throughout the project.

<details open>
<summary><strong>🗺️ Open the Foundry map</strong></summary>

```mermaid
flowchart TD
    F["🔬 GaugeGap Foundry"]
    F --> X["◼️ Experience / Experiment<br/>interactive evidence interface"]
    F --> L["🧬 Lagrangian Forge<br/>fields · vertices · symmetry breaking"]
    F --> A["⚖️ Anomaly Forge<br/>charges · constraints · cancellation"]
    F --> S["🧭 Search Forge<br/>paths · proofs · pattern controls"]
    F --> CE["🧨 Counterexample Forge<br/>exact witnesses · reconstruction · proofpacks"]
    F --> HF["◻️ Hadamard Forge<br/>exact existence witnesses · H·Hᵀ = nI"]
    F --> I["🪞 InfoGap<br/>quantum no-hiding theorem"]
    F --> U["🧠 UQT Forge<br/>finite quantum algebra controls"]
    F --> K["🧵 Compactification Forge<br/>hidden-dimension spectra"]
    F --> H["👁️ Perception Forge<br/>fitness interface games"]
    F --> RP["🧭 Radical Pair Forge<br/>spin-chemistry compass"]
    F --> G["⚛️ GaugeGap<br/>finite gauge systems"]
    F --> FL["🌊 FlowGap<br/>PDEs + nonlinear dynamics"]
    F --> C["📈 CurveRank<br/>finite spectral screening"]
    F --> N["🛰️ NetGap<br/>photonic quantum switch"]
    F --> P["🌐 Physical limits<br/>certified finite cores"]
    F --> D["🧩 DSLs<br/>Spectra · Verdict"]
    F --> LN["🧾 Lean forge<br/>44 kernel-checked nodes"]

    X --> X1["Canvas · WebAudio · equations · manifests"]
    L --> L1["SU(3)c × SU(2)L × U(1)Y<br/>interaction hypergraph · audits"]
    A --> A1["exact rational anomalies<br/>hypercharge solver · Witten parity"]
    S --> S1["Dijkstra baseline · A* heuristic contract<br/>symbolic null models"]
    CE --> CE1["constant Jacobian gate · exact collision<br/>REPRODUCED → REDISCOVERED → DISCOVERED"]
    HF --> HF1["±1 alphabet gate · exact Gram identity<br/>Williamson search · packed witnesses"]
    I --> I1["exact dilation · Bell pair<br/>recoverable state · Coq certificate"]
    U --> U1["Z11 · Z11* · S4<br/>reversibility ledger"]
    K --> K1["S1 · T2<br/>KK + winding towers"]
    H --> H1["truth-coded bins<br/>fitness-interface bins"]
    RP --> RP1["anisotropic hyperfine → compass<br/>isotropic → nothing · Φ(B) = Φ(−B)"]
    G --> G1["Z₂ → U(1) → SU(2) → SU(3 scaffold"]
    FL --> FL1["Burgers · Rössler · Lorenz · Thomas"]
    C --> C1["interval eigenvalues<br/>negative-result certificates"]
    N --> N1["non-blocking routing unitary<br/>fidelity + entanglement preserved"]
    P --> P1["energy · time · information · geometry"]
    D --> D1["claims fail closed"]
    LN --> LN1["anomaly · no-hiding · Gram<br/>variational · reversibility"]

    classDef main fill:#eef6ff,stroke:#0969da,color:#111;
    classDef edge fill:#f6f0ff,stroke:#6929c4,color:#111;
    class F main;
    class X,L,A,S,CE,I,U,K,H,G,FL,C,N,P,D,LN edge;
```

</details>

---

## ◼️ Foundry Experience — experience ↔ experiment

The repository has a self-contained browser interface inspired by the conceptual split between Ryoji Ikeda's **`supersymmetry [experience]`** and **`supersymmetry [experiment]`**: one mode emphasizes immersion, while the other exposes apparatus, controls, evidence, and process. The implementation does not copy the original artwork, sound, photography, or software.

**▶ Play it live:** the complete bundle is published at
[xioaisolutions.github.io/gaugegap-foundry/foundry-experience](https://xioaisolutions.github.io/gaugegap-foundry/foundry-experience/)
on every push to `main` (`.github/workflows/pages.yml`). Attractor scenes include an
**Export proofpack** button that downloads a content-hashed JSON evidence file —
live slider parameters, RK4 solver settings, trajectory digest, and the claim
boundary (schema `gaugegap.browser_attractor_proofpack.v1`). Browser packs are
per-engine reproducible numerical artifacts, not formal certificates. Verify a
downloaded pack offline with
`python3 scripts/verify_browser_proofpack.py <pack.json>` — it recomputes the
content hash (cross-language canonical JSON, ECMAScript number formatting) and
checks the schema and claim boundary.

<p align="center">
  <img src="figures/foundry-experience/preview.svg" alt="Foundry Experience preview" width="780"/>
</p>

| Mode | Purpose | What appears |
|---|---|---|
| **Experience** | sensory traversal of verified finite data | auto-cycling scenes, progressive trajectories, rotating geometry, equation fields, scan fields, WebAudio sonification, live schema and commit ticker |
| **Experiment** | inspect and manipulate the apparatus | equations, ODE, Standard Model, and hypercharge sliders; browser-side RK4 reintegration; anomaly residuals; projections; DMD and interval diagnostics; Lagrangian and Hamiltonian audits; provenance; claim boundaries |

Fifteen scenes ship in the complete generated bundle (`gaugegap.foundry_experience.v6`):

1. Rössler dynamics;
2. Lorenz dynamics;
3. Thomas cyclic dynamics;
4. finite gauge lattice with highlighted Wilson-loop path;
5. exact finite SU(3) octet/decuplet weight geometry;
6. Lagrangian Forge interaction graph, equation wall, symmetry-breaking view, and vertex atlas;
7. Anomaly Forge balance ring, triangle channels, fractional-charge cards, and anomaly-free surface;
8. InfoGap no-hiding dilation — the system qubit goes maximally mixed while the original state stays recoverable from the complement;
9. Bell-state entanglement boundary with CHSH and no-signaling checks;
10. UQT-inspired finite quantum algebra controls;
11. compactification toy spectra for hidden circle/torus dimensions;
12. fitness-interface vs truth-coded perception game;
13. Menger sponge finite fractal-topology stages;
14. canonical Z₂ and truncated U(1) spectra;
15. dimensionless Compton–Schwarzschild mass-radius limits.

```mermaid
flowchart LR
    MODE["Experience / Experiment"] --> DATA["finite deterministic datasets"]
    SM["canonical Standard Model catalog"] --> GRAPH["interaction hypergraph"]
    SM --> LA["Lagrangian audits"]
    SM --> AN["exact anomaly audit"]
    DATA --> DMD["Koopman / DMD"]
    DATA --> IV["interval Picard enclosure"]
    DATA --> HAM["canonical Hamiltonian audit"]
    DMD --> MAN["research claim manifest"]
    IV --> MAN
    HAM --> MAN
    GRAPH --> MAN
    LA --> MAN
    AN --> MAN
    MAN --> UI["Canvas + WebAudio + evidence panels"]
    GRAPH --> UI
    AN --> UI
```

<details open>
<summary><strong>▶️ Generate and open the complete interface</strong></summary>

```bash
foundry run foundry-experience-v2
# focused aliases
foundry run lagrangian-forge
foundry run anomaly-forge
foundry run anomaly-forge-experience
```

The original seven-scene generator remains available as the stable base implementation:

```bash
foundry run foundry-experience
# or
make experience
```

Then open:

```text
site/foundry-experience/index.html
```

The generated site uses only HTML, CSS, Canvas, vanilla JavaScript, and optional WebAudio. It has no CDN or external JavaScript dependency.

Run the cross-track integration benchmark:

```bash
foundry run quantum-reality-forges
foundry run topology-entanglement-forges
foundry run brainsnn-showcase
foundry run deep-boil-smoke
foundry run deep-boil-0001
foundry run deep-boil-all
# or
make deep-boil
```

</details>

The supporting substrate is reusable outside the interface:

- `src/gaugegap/koopman.py` — exact finite-data DMD, delay embeddings, dominant-mode summaries;
- `src/gaugegap/validated_dynamics.py` — Picard-inclusion interval steps for Rössler, Lorenz, and Thomas;
- `src/gaugegap/hamiltonian_factory.py` — canonical finite Hamiltonian construction and Hermiticity/gap audits;
- `src/gaugegap/standard_model_catalog.py` — canonical Standard Model sectors, fields, interactions, controls, and tree-level relations;
- `src/gaugegap/interaction_graph.py` — deterministic interaction hypergraph;
- `src/gaugegap/lagrangian_audit.py` — fail-closed charge, dimension, reference, mixing, and source-boundary audits;
- `src/gaugegap/anomaly_audit.py` — exact rational local and global gauge-anomaly coefficients;
- `src/gaugegap/hypercharge_solver.py` — assumption-labelled minimal and right-neutrino charge solutions;
- `src/gaugegap/search_forge.py` — deterministic weighted graphs, Dijkstra, A*, heuristic checks, and hashed certificates;
- `src/gaugegap/scientific_search_spaces.py` — exact anomaly-repair and research-maturity search spaces;
- `src/gaugegap/symbolic_search.py` — historical ciphers and deterministic null-model controls;
- `src/gaugegap/counterexample_forge.py` — exact sparse-polynomial maps, symbolic Jacobian gates, collision witnesses, and deterministic proofpacks;
- `src/gaugegap/counterexample_reconstruct.py` — bounded structured reconstruction without supplying the final coefficient tuple;
- `src/gaugegap/quantum/uqt_forge.py` — UQT-inspired finite algebra tables, reversibility controls, and circuit accounting;
- `src/gaugegap/compactification_forge.py` — finite compactification spectra and cutoff-visibility checks;
- `src/gaugegap/perception_forge.py` — finite fitness-interface perception games with rich-truth controls;
- `src/gaugegap/fractal_topology_forge.py` — finite Menger sponge stage identities, volume/surface trends, and dimension boundary;
- `src/gaugegap/entanglement_forge.py` — finite Bell-state CHSH/no-signaling checks and Bluetooth-analogy boundary;
- `src/gaugegap/quantum_gap.py` — the fail-closed finite Quantum Gap synthesis functional;
- `src/gaugegap/research_manifest.py` — fail-closed claim levels tied to hashed evidence artifacts.

### Quantum Gap Functional

Deep Boil now emits a bounded synthesis scalar called the **Quantum Gap Functional**:

```text
Q_gap = B * exp((sum_i w_i log(eps + g_i)) / (sum_i w_i))
```

Here each `g_i` is a normalized finite separation term in `[0, 1]`, each `w_i`
is an explicit weight, and `B` is a fail-closed boundary gate.  If any registered
finite validation gate fails, `B = 0` and the score is zero.

The current Deep Boil terms are:

- normalized Hamiltonian spectral gap;
- validated nonlinear-dynamics coherence from interval-gated DMD residuals;
- UQT-inspired reversibility gap between reversible algebra tasks and the irreversible multiplication-by-zero control;
- UQT-like circuit unitarity confidence;
- compactification cutoff-visibility gap;
- fitness-interface payoff advantage over truth-coded perception bins.
- fractal-topology gap from finite Menger sponge volume, surface, and dimension scores;
- entanglement nonlocality gap from CHSH violation gated by no-signaling residual.

This is our repository-level finite evidence formula.  It is not a physical
constant, not a quantum-gravity law, not a continuum mass-gap proof, and not
evidence for extra dimensions, conscious realism, faster-than-light
communication, completed fractal topology, or general quantum AI.

📖 [`docs/foundry-experience.md`](docs/foundry-experience.md) · 🧬 [`docs/lagrangian-forge.md`](docs/lagrangian-forge.md) · ⚖️ [`docs/anomaly-forge.md`](docs/anomaly-forge.md) · 🧭 [`docs/search-forge.md`](docs/search-forge.md) · ✅ [`docs/deep-boil-verification.md`](docs/deep-boil-verification.md)

> 🧭 **Boundary:** the interface communicates and explores finite computations and canonical symbolic structure. It does not turn visual complexity, generated sound, a finite-time Lyapunov estimate, a finite lattice gap, or a tree-level Standard Model catalog into a continuum theorem.

---

## 🧬 Lagrangian Forge — from symmetry to matter

Lagrangian Forge turns the visual density of a full expanded Standard Model blackboard into an inspectable scientific system. The artistic blackboard is inspiration only; the source of truth is the compact canonical sector decomposition.

```text
SU(3)c × SU(2)L × U(1)Y
        ↓ fields + interactions
      electroweak breaking
        ↓ masses + vertices
      finite audited scene
```

The four browser views are:

| Selector | View |
|---|---|
| `x / y` | interaction hypergraph |
| `x / z` | animated equation wall |
| `y / z` | electroweak symmetry breaking and tree-level masses |
| `rotating 3-D` | vertex atlas |

The scene audits unique identifiers, field and sector references, electric-charge conservation, operator dimensions, Hermitian partner declarations, coupling labels, finite parameters, neutral mass-matrix symmetry, the tree-level massless photon, photon/Z mixing orthogonality, and explicit source and gauge-convention boundaries.

```bash
foundry run lagrangian-forge
```

> 🧭 **Boundary:** this is a finite symbolic catalog, interaction graph, structural audit, and tree-level calculator—not a scattering-amplitude engine, loop calculation, path-integral evaluation, nonperturbative continuum construction, or Yang–Mills mass-gap proof.

---

<a id="anomaly-forge"></a>
## ⚖️ Anomaly Forge — why the fractions fit

Anomaly Forge turns the familiar `+2/3` and `−1/3` quark charges into a live consistency apparatus. The backend uses exact rational arithmetic; the browser lets you move the hypercharges and watch the anomaly channels leave zero.

<p align="center">
  <img src="figures/anomaly-forge/charge-cancellation.svg" alt="Anomaly Forge charge-cancellation map" width="820"/>
</p>

| View | What moves |
|---|---|
| **anomaly balance** | four residual channels switch from green zeroes to red inconsistencies |
| **triangle channels** | `SU(3)²-U(1)`, `SU(2)²-U(1)`, `U(1)³`, and gravity mixing |
| **fractional charges** | live `u`, `d`, proton `uud`, and neutron `udd` charges |
| **constraint surface** | the current assignment moves relative to exact cancellation |

<details open>
<summary><strong>🧪 Try to break the charge assignment</strong></summary>

```bash
foundry run anomaly-forge
foundry run anomaly-forge-experience

# Deliberately move Y_u away from 2/3; --require-pass exits nonzero.
python scripts/run_anomaly_forge.py --y-u 7/10 --require-pass
```

Inside the generated interface, choose **Anomaly Forge** and drag `y_u`, `y_q`, or the colour count. The default point has:

```text
Y_Q = 1/6   Y_u = 2/3   Y_d = -1/3
Y_L = -1/2  Y_e = -1

SU(3)²-U(1) = 0   SU(2)²-U(1) = 0
U(1)³       = 0   gravity²-U(1) = 0
proton      = +1  neutron        = 0
```

</details>

The solver reports its assumptions. Without a right-handed neutrino, the minimal assignment is unique under the declared Higgs and Yukawa assumptions. Adding a Dirac right-handed neutrino exposes the remaining one-parameter anomaly-free family instead of hiding it.

> 🧭 **Boundary:** exact cancellation is proved only for the declared finite chiral field inventory and conventions. It does not show that these charges are unique across every possible theory, construct the continuum Standard Model, or solve a Millennium Prize problem.

---

<a id="search-forge"></a>
## 🧭 Search Forge — certified paths and pattern controls

Search Forge is the shared finite-search layer beneath anomaly repair, research routing, and controlled symbolic experiments. Dijkstra provides the exact non-negative-edge baseline; A* adds direction only through a declared heuristic contract that is checked against every edge in the finite graph.

<p align="center">
  <img src="figures/search-forge/search-forge.svg" alt="Search Forge Dijkstra and A-star comparison" width="920"/>
</p>

| Layer | What it does | Boundary |
|---|---|---|
| **Dijkstra** | least-cost path on a declared finite graph | requires finite non-negative edge costs |
| **A\*** | combines accumulated cost with a goal heuristic | optimality requires the declared heuristic contract |
| **Scientific spaces** | repairs a perturbed hypercharge and ranks research-maturity routes | searches only the registered candidate graph |
| **Symbolic lab** | evaluates historical letter-number systems and compares them with deterministic null controls | equal values are associations, not causal evidence |

```bash
foundry run search-forge
foundry run symbolic-search-lab
```

The offline bundle writes `site/search-forge/index.html`, a JSON evidence record, and a reproducible SVG preview. Every result includes the path, cost, expansion order, graph hash, heuristic metadata, result hash, and explicit claim boundary.

> 🧭 **Boundary:** finding a path does not prove that the graph exhausts every physical theory, proof strategy, or interpretation. Symbolic equality does not establish causality, prediction, or a physical mechanism.

---

<a id="counterexample-forge"></a>
## 🧨 Counterexample Forge — search for the smallest exact falsifier

Counterexample Forge turns a universal mathematical claim into an executable question:

> **What is the smallest explicit object that would make this statement false?**

Models may propose candidates, but confidence never certifies them. A candidate advances only through exact arithmetic, independent fail-closed gates, deterministic serialization, and a content-hashed evidence bundle.

### First benchmark: an exact Jacobian collision

The known-answer task is a public polynomial map `F : C³ → C³`. GaugeGap verifies, with rational arithmetic only, that:

- `det(JF) = -2` identically;
- three pairwise-distinct exact points share the image `(-1/4, 0, 0)`;
- changing a witness, duplicating a point, changing the expected determinant, or supplying floating-point evidence fails closed;
- repeated runs reproduce the same candidate and proofpack hashes.

### Structured reconstruction result

The reconstruction runner does **not** receive the published final coefficient tuple. It searches the declared family

```text
t  = 1 + x y
F1 = t³z + y²t(a + bxy)
F2 = y + cxt²z + cxy²(a + bxy)
F3 = dx + ex²y − x³z
```

After reducing the constant-Jacobian equations to

```text
a = -4e/3,  b = -e,  c = -9/e,  d = -2e/3,  e ≠ 0,
```

it checks every nonzero integer `e` from `-8` through `8` against the exact collision constraints. One candidate survives:

```text
e = -3  →  (a, b, c, d, e) = (4, 3, 3, 2, -3)
det(JF) = -2
common image = (-1/4, 0, 0)
```

This is labelled **REDISCOVERED within a declared ansatz**—not blind search and not a new mathematical discovery.

```bash
foundry run counterexample-forge-0001-verify
foundry run counterexample-forge-0001-reconstruct
foundry run counterexample-forge-smoke
```

| Label | Meaning |
|---|---|
| **REPRODUCED** | exact verification of a previously public witness |
| **REDISCOVERED** | bounded search recovers an existing witness without receiving its final representation |
| **DISCOVERED** | a candidate believed new, independently checked and released with a proofpack |

📖 [`docs/counterexample-forge.md`](docs/counterexample-forge.md)

> 🧭 **Boundary:** the reconstruction is exact but structurally guided. It proves the registered finite identities and records the search performed; it does not establish minimality, novelty, a general autonomous theorem solver, or a result for any separately open lower-dimensional case.

---

<a id="hadamard-forge"></a>
## ◻️ Hadamard Forge — exact existence witnesses

Where Counterexample Forge certifies that something *cannot* hold, Hadamard Forge certifies that something *does* — with the same discipline. A Hadamard matrix of order `n` is an `n × n` matrix over `{+1, −1}` whose rows are pairwise orthogonal, so the whole claim is one finite integer identity:

```text
H · Hᵀ = n · I
```

No floating point is involved anywhere. Rows are arbitrary-precision bitmasks and every inner product is `n − 2·popcount(rowᵢ XOR rowⱼ)` — the exact integer form, machine-checked against the textbook definition in [`formal/hadamard/gram_identity.v`](formal/hadamard/gram_identity.v).

| Concern | What it does | What it is trusted for |
|---|---|---|
| **Construction** | emits a witness (Sylvester, Paley I/II, Kronecker) | nothing — its output is verified like any other |
| **Ingestion** | decodes an external witness file | nothing — every entry is re-checked |
| **Verification** | discharges exact integer gates | this alone certifies |

Gates: `±1` alphabet and square shape at ingestion, `n ∈ {1,2}` or `4 | n`, the Gram diagonal equal to `n`, every off-diagonal exactly `0`, an independent transpose recomputation, and an optional expected row digest. Flip one sign in an order-20 witness and the largest off-diagonal Gram entry moves from `0` to `2` — no proofpack is written.

```bash
foundry run hadamard-forge-smoke        # order 20, reduced CI gate
foundry run hadamard-forge-0001-verify  # order 168, full proofpack
foundry run hadamard-forge-0001-survey  # constructor coverage up to 2000
```

### Searching, not just reproducing

Closed-form constructors can only ever earn `REPRODUCED`. The Williamson lane earns the next label: handed an order and nothing else, it searches the symmetric circulant family for four blocks with `A² + B² + C² + D² = 4n·I` — an integer condition on periodic autocorrelations — and reports what it examined.

```bash
foundry run hadamard-forge-0003-search-0092   # order 92, under a second
```

| Stage | Order 92 (`n = 23`) |
|---|---|
| symmetric rows enumerated | 2,048 |
| surviving the density bound `PSD ≤ 4n` | 1,212 |
| admissible row-sum partitions | `{1,1,3,9}`, `{3,3,5,7}` |
| pair sums indexed | 64,009 |

The partition constraint comes from the same identity at frequency zero — `σa² + σb² + σc² + σd² = 4n` — and is what makes the search cheap. Neither prefilter is trusted: they are necessary conditions that can only discard hopeless candidates, and whatever survives has its autocorrelation identity re-checked in exact Python integers before the assembled matrix faces the usual gates.

Three outcomes, three meanings: `QUADRUPLE_FOUND` certifies one matrix of order `4n`; `FAMILY_EXHAUSTED_NO_QUADRUPLE` says the symmetric family is empty for that order and **nothing** about whether the order is constructible another way; `SEARCH_BUDGET_EXCEEDED` certifies nothing at all. Order 140 stops on the budget and says so rather than reporting an empty family.

The search settles four of the eight sub-200 orders the constructors miss — 52, 92, 100, 116 — each with a verified witness in `results/hadamard-forge-0003/`.

The survey records which admissible orders **this repository** covers (350 by construction up to 2000, 6 more reachable by search) and which it cannot settle at all (146, including 668). Those are gaps in this repository, not claims about the literature — order 92 was constructible since 1962 by methods not implemented here, and it sat in that list until the search lane existed. Orders it still cannot settle are reachable through the ingestion lane, which verifies an external witness with the identical gates:

```bash
python scripts/run_hadamard_forge.py --witness path/to/witness.json \
  --expected-order 668 --output-dir results/hadamard-forge-0002
```

`hadamard-forge-0002` sits at `status: awaiting_witness` and records **no claim** for order 668 until a witness file passes the gates. An empty result is the correct output when no witness exists locally.

The Foundry Experience carries the order-168 witness as a scene that **re-verifies it in the browser** — decoding the packed rows and recomputing all 14,028 row pairs as integers, reporting `max |off-diagonal| = 0` beside the Python gate results.

📖 [`docs/hadamard-forge.md`](docs/hadamard-forge.md) · 📣 [`docs/share-kit.md`](docs/share-kit.md) — the numbers, the copy, and the phrases this work does not earn

> 🧭 **Boundary:** verifying a witness of order `n` establishes the exact existence of one `n × n` Hadamard matrix. It is not a proof of the Hadamard conjecture, establishes no equivalence-class or minimality statement, and says nothing about orders for which no witness was verified. Reproducing a classical construction is labelled **REPRODUCED**.

---

<a id="infogap"></a>
## 🪞 InfoGap — the quantum no-hiding theorem, exactly

InfoGap takes a counter-intuitive information claim and turns it into an exact, finite, machine-checkable circuit. The no-hiding theorem says that when a process erases all dependence on an unknown input state from one subsystem, that information cannot hide in correlations — in a unitary dilation it must reappear, intact, in the complement.

```text
input:   |ψ⟩_S |0⟩_A |0⟩_B
circuit: SWAP(S,B) → H(S) → CNOT(S,A)
output:  |Φ⁺⟩_SA ⊗ |ψ⟩_B
```

| What the run shows | Finite statement |
|---|---|
| **System qubit erased** | the reduced state of `S` is maximally mixed, independent of the input `|ψ⟩` |
| **Information conserved** | the original `|ψ⟩` is recovered exactly on the complementary qubit `B` |
| **Fixed residue** | `S,A` form a Bell pair `|Φ⁺⟩` that carries none of the input |
| **Discharged certificate** | `formal/infogap/no_hiding_finite.v` proves the finite identity with no holes |

```bash
foundry run infogap-0001-no-hiding
foundry run infogap-smoke
```

📖 [`docs/no-hiding-theorem.md`](docs/no-hiding-theorem.md)

> 🧭 **Boundary:** this certifies one exact finite-dimensional realization of the no-hiding theorem on specified qubits. It is not a continuum field-theory statement, an information-loss-paradox resolution, or a Millennium Prize result.

---

## 🌀 Attractor Forge — nonlinear dynamics you can inspect

Attractor Forge is the FlowGap nonlinear-dynamics laboratory. It does more than draw a familiar spiral or butterfly: each run produces a complete finite evidence bundle. In the [published Foundry Experience](https://xioaisolutions.github.io/gaugegap-foundry/foundry-experience/), the same attractor scenes carry an **Export proofpack** button so anyone can download the exact parameters, solver settings, and trajectory hash behind what they see on screen.

<p align="center">
  <img src="figures/attractor-forge/rossler_xy.svg" alt="Rössler attractor finite trajectory" width="720"/>
</p>

```mermaid
flowchart LR
    EQ["equations + analytic Jacobian"] --> RK["deterministic RK4 trajectory"]
    RK --> FP["fixed points + stability"]
    RK --> PS["Poincaré section"]
    RK --> LY["Lyapunov spectrum"]
    RK --> RC["recurrence + dimension fit"]
    PS --> RM["return map"]
    LY --> KY["Kaplan–Yorke estimate"]
    FP --> CERT["Lean / Coq divergence bound"]
    RM --> OUT["SVG · CSV · JSON · HTML explorer"]
    KY --> OUT
    RC --> OUT
    CERT --> OUT
```

| System | Default finite model | Exact divergence statement | Formal boundary |
|---|---|---|---|
| **Rössler** | `a=0.2, b=0.2, c=5.7` | `div f = a + x − c` | contraction is certified only in the stated region |
| **Lorenz** | `σ=10, ρ=28, β=8/3` | `div f = −(σ+1+β)` | global volume contraction for non-negative `σ, β` |
| **Thomas** | `b=0.208186` | `div f = −3b` | global volume contraction for `b>0` |

A full run emits:

- deterministic trajectory and sampled phase projections;
- fixed-point residuals and Jacobian eigenvalues;
- linearly interpolated Poincaré crossings and a return map;
- all three finite-time Lyapunov exponents using variational QR evolution;
- Kaplan–Yorke dimension estimate;
- `dt`, `dt/2`, `dt/4` short-horizon consistency checks;
- nearby-trajectory sensitivity and threshold-crossing time;
- FFT peaks, recurrence rate, and correlation-dimension fit quality;
- optional bifurcation-style parameter sweeps;
- SVG figures, CSV data, JSON summary, JSONL ledger, hashes, report, and a self-contained rotating HTML explorer;
- hole-free Lean and Coq source for the exact divergence inequality being claimed.

<details>
<summary><strong>▶️ Run Rössler, Lorenz, or Thomas</strong></summary>

```bash
foundry run flowgap-0002-rossler
foundry run flowgap-0003-lorenz
foundry run flowgap-0004-thomas

# all three
foundry run attractor-forge
```

Custom Rössler run:

```bash
python scripts/run_attractor_forge.py \
  --system rossler \
  --params a=0.2,b=0.2,c=5.7 \
  --dt 0.01 \
  --steps 30000 \
  --transient 5000 \
  --lyapunov-steps 30000 \
  --bifurcation-points 24 \
  --output-dir results/flowgap-0002-attractor-forge
```

Open `attractor_explorer.html` inside the result directory for the rotating 3-D view.

</details>

> 🧭 **Boundary:** a positive finite-time Lyapunov estimate, a fractal-looking projection, or a good correlation-dimension fit is numerical evidence for the configured finite integration. It is not a formal proof of a global strange attractor, ergodicity, or chaos in the continuum system. See [`docs/attractor-forge.md`](docs/attractor-forge.md).

---

## 🌐 The web of physical limits

Each member begins with a popular physics claim and strips it down to the one genuine, exactly computable statement it contains. That statement is then reproduced numerically and, where supported, emitted as a discharged Lean 4 / Coq inequality and independently rechecked.

<p align="center">
  <img src="figures/physical-limits/web.svg" alt="The web of physical limits" width="680"/>
</p>

| Member | Currencies | Certified finite statement |
|---|---|---|
| Quantum speed limit | time ↔ energy | `t ≥ τ_QSL` |
| Temporal double slit | time ↔ frequency | `Δω = 2π/Δt`, `σ_t σ_ω ≥ ½` |
| Sonification / sampling | time ↔ frequency | aliasing fold `0 < f_s − f < f_s/2` |
| Ergotropy / passivity | work ↔ entropy | `0 ≤ W ≤ ⟨H⟩ − E₀` |
| Decoherence / branching | information | `1 ≤ N_eff ≤ d` |
| Landauer principle | information ↔ energy | `W ≥ k_B T ln 2` |
| Bekenstein bound | information ↔ energy ↔ geometry | `S ≤ 2πRE` |
| Alcubierre energy condition | energy ↔ geometry | `ρ ≤ 0` in the displayed model |
| Cherenkov cone | velocity ↔ geometry | `cos θc = 1/(nβ)`, `β > 1/n` |
| Lieb–Robinson cone | information ↔ time | `x(t) ≤ v_LR t + ξ` |
| Compton–Schwarzschild | mass ↔ geometry | `R² ≥ R_s λ_C = 2ℓ_P²` |
| Quantum Zeno effect | measurement ↔ time | survival `≥ 1 − (ΔE T)²/N` |

### The cosmic mass–radius boundary

Plot objects by mass and radius and two limits seal off the lower-left region: compress past the Schwarzschild radius and the object is inside a horizon; localize below the Compton wavelength and the single-particle description breaks down. Their crossing identifies the Planck-scale region.

<p align="center">
  <img src="figures/physical-limits/mass_radius.svg" alt="Cosmic mass-radius diagram" width="680"/>
</p>

### The certificate ladder

<p align="center">
  <img src="figures/physical-limits/ladder.svg" alt="Certificate ladder" width="760"/>
</p>

<details>
<summary><strong>📜 What one emitted certificate looks like</strong></summary>

```coq
Require Import Reals. Require Import Lra. Open Scope R_scope.
Section ComptonSchwarzschild_Planck.
Variables Rad Rs Lc : R.
Hypothesis Rad_nonneg : Rad >= 0.
Hypothesis Rs_pos : Rs > 0.
Hypothesis Lc_pos : Lc > 0.
Hypothesis not_bh : Rad >= Rs.
Hypothesis localizable : Rad >= Lc.
Theorem planck_floor : Rad * Rad >= Rs * Lc.
Proof. nra. Qed.
End ComptonSchwarzschild_Planck.
```

The assumptions are visible. The theorem does not silently claim more than those assumptions support.

</details>

### 🖼️ Physical-limits gallery

| | | |
|:---:|:---:|:---:|
| <img src="figures/physical-limits/entanglement-dynamics__entanglement_buildup.svg" width="240"/><br/>**Entanglement build-up** | <img src="figures/physical-limits/entanglement-speed-limit__qsl_floor_vs_coupling.svg" width="240"/><br/>**Quantum speed-limit floor** | <img src="figures/physical-limits/temporal-double-slit__spectral_fringes.svg" width="240"/><br/>**Temporal diffraction** |
| <img src="figures/physical-limits/decoherence-branching__decoherence_branching.svg" width="240"/><br/>**Decoherence branches** | <img src="figures/physical-limits/ergotropy__extracted_work.svg" width="240"/><br/>**Extractable work saturates** | <img src="figures/physical-limits/alcubierre-warp__energy_density_profile.svg" width="240"/><br/>**Warp profile requires negative energy density** |
| <img src="figures/physical-limits/cherenkov__cherenkov_cone.svg" width="240"/><br/>**Cherenkov cone** | <img src="figures/physical-limits/lieb-robinson__light_cone.svg" width="240"/><br/>**Lieb–Robinson cone** | <img src="figures/physical-limits/mass_radius.svg" width="240"/><br/>**Mass–radius floor** |

📖 [`docs/physical-limits-web.md`](docs/physical-limits-web.md) · 🧭 [`docs/epistemics-and-claim-boundaries.md`](docs/epistemics-and-claim-boundaries.md) · 🖼️ [`figures/physical-limits/`](figures/physical-limits/)

> 🧭 **Boundary:** these are finite-system or semiclassical demonstrations of established bounds—not a buildable warp drive, free-energy device, or continuum theorem.

---

## 🎲 The web of inference traps

The same verification discipline applied to statistics and decision theory: famous puzzles are reduced to exact bounded calculations rather than hand-waving or Monte Carlo alone.

<p align="center">
  <img src="figures/inference-traps/web.svg" alt="The web of inference traps" width="760"/>
</p>

| Trap | Family | Exactly computable core |
|---|---|---|
| St. Petersburg paradox | heavy tail | truncated EV grows; bounded-utility certainty equivalent remains finite |
| Power law | heavy tail | scale-free tail and moment-divergence threshold |
| Regression to the mean | conditioning | `E[Y|X=x]=ρx` |
| Survivorship bias | selection | survivor hit-rate reverses the naive armour conclusion |
| Berkson paradox | collider | independent traits anti-correlate after selection |
| Simpson paradox | confounding | subgroup and aggregate directions can reverse |
| Bayes theorem | correction | base rates dominate apparently accurate tests |

<details>
<summary><strong>🎲 Run several traps yourself</strong></summary>

```python
>>> from gaugegap.decision.bayes import analyze_bayes
>>> analyze_bayes().posterior_positive
0.0194...  # 99% test, 0.1% prevalence: the posterior is about 1.9%

>>> from gaugegap.decision.st_petersburg import analyze_st_petersburg
>>> result = analyze_st_petersburg()
>>> result.truncated_ev_sample[40], round(result.log_utility_certainty_equivalent, 6)
(40.0, 4.0)

>>> from gaugegap.decision.berksons_paradox import selected_correlation
>>> selected_correlation(0.5, 0.5)
-0.5
```

</details>

📖 [`docs/inference-traps.md`](docs/inference-traps.md)

> 🧭 **Boundary:** exact textbook decision-theory demonstrations—not financial, medical, or behavioural advice.

---

## 🧊 Superconducting qubits — certified from first principles

A plain LC circuit has equally spaced energy levels, making `0→1` hard to address independently from `1→2`. A Josephson junction introduces the nonlinear term that creates anharmonicity:

```text
H = 4 E_C (n − n_g)² − E_J cos(φ)
```

| Quantity | Finite result |
|---|---|
| Anharmonicity `α = ω₁₂ − ω₀₁` | approaches `−E_C`; the qubit transition becomes addressable |
| Certified `α` enclosure | interval remains strictly negative in the configured finite truncation |
| Charge dispersion | falls approximately as `exp(−√(8E_J/E_C))` |

```python
>>> from gaugegap.quantum.transmon import analyze_transmon
>>> result = analyze_transmon(EJ=50, EC=1)
>>> round(result.anharmonicity_over_EC, 3), result.is_anharmonic_certified
(-1.149, True)
```

📖 [`docs/transmon.md`](docs/transmon.md)

> 🧭 **Boundary:** finite charge-basis transmon modelling—not a fabrication, materials, coherence-time, or specific-device claim.

---

## ⚛️ GaugeGap Track — finite gauge-system benchmarks

```mermaid
flowchart LR
    Z2["Z₂<br/>Ising / plaquette"] --> U1["U(1)<br/>compact gauge"]
    U1 --> SU2["SU(2)<br/>pure + matter"]
    SU2 --> SU3["SU(3)<br/>prototype scaffold"]
    SU3 --> R(["continuum<br/>research questions"])
    classDef done fill:#e7f7ec,stroke:#1a7f37,color:#111;
    classDef proto fill:#fff4e5,stroke:#bc4c00,color:#111;
    classDef open fill:#eef2ff,stroke:#4b5bd6,color:#111;
    class Z2,U1,SU2 done;
    class SU3 proto;
    class R open;
```

| ID | Benchmark | Status and scope |
|---|---|---|
| `gaugegap-0001` | Z₂ dual-chain / Ising sanity | exact finite baseline |
| `gaugegap-0002` | Z₂ plaquette chain | Pauli-compatible finite model |
| `gaugegap-u1-0001` | compact U(1) | truncated link Hilbert spaces |
| `gaugegap-0003` | SU(2) pure gauge | finite non-abelian benchmark |
| `gaugegap-0004` | SU(2) gauge-matter / hardware readiness | local checks before optional provider submission |
| `gaugegap-0005` | SU(3) scaffold | explicit `prototype_scaffold` status |
| `gaugegap-0006` | SU(3) **exact single plaquette** | exact character-basis Hamiltonian; real magnetic term + Wilson loop; Gauss law by construction |
| `gaugegap-search-0001` | finite gap-candidate search | ranks size survival, perturbation stability, replicas, residuals |

<p align="center">
  <img src="figures/octet_weight_diagram.svg" alt="SU(3) octet weight diagram" width="330"/>
  &nbsp;&nbsp;
  <img src="figures/decuplet_weight_diagram.svg" alt="SU(3) decuplet weight diagram" width="330"/>
</p>

The SU(3) exact building block now exists: `gaugegap-0006` supplies the exactly-tractable
single-plaquette case the multi-plaquette scaffold (`gaugegap-0005`) is missing — a genuinely
gauge-invariant Kogut–Susskind Hamiltonian in the irrep (character) basis with a *real*
magnetic term via the exact fusion rule `(p,q) ⊗ (1,0)`, a real Wilson loop `⟨(1/3) Re Tr U⟩`,
Gauss's law satisfied by construction, and truncation convergence. The `gaugegap-0005` scaffold
is unchanged and still honestly bounded.

```bash
foundry run gaugegap-0006-su3-plaquette
```

> 🧭 **Boundary:** all GaugeGap results are finite-lattice or finite-Hilbert-space benchmarks. `gaugegap-0006` is an exact *single-plaquette* SU(3) truncation — not a multi-plaquette lattice, a continuum limit, or a Yang–Mills mass-gap claim. There is no continuum Yang–Mills mass-gap claim.

---

## 🌊 FlowGap Track — finite PDE and nonlinear systems

| ID | System | Evidence bundle |
|---|---|---|
| `flowgap-0001` | viscous Burgers surrogate | finite differences, residuals, stability and convergence observables |
| `flowgap-0002-rossler` | Rössler flow | attractor diagnostics + regional contraction certificate |
| `flowgap-0003-lorenz` | Lorenz flow | attractor diagnostics + global volume-contraction certificate |
| `flowgap-0004-thomas` | Thomas cyclic flow | attractor diagnostics + global volume-contraction certificate |
| `flowgap-0005-navier-stokes` | 2D incompressible Navier–Stokes surrogate | Taylor–Green vortex via Chorin projection: monotone energy decay, divergence control, analytic decay-rate convergence under grid refinement |

The full incompressible Navier–Stokes equations map term-by-term onto FlowGap code: the convective `(u·∇)u` and viscous `ν∇²u` terms are the Burgers surrogate, continuity `∇·u = 0` is enforced by the pressure-Poisson projection, and Lorenz is a truncated convection model. The Taylor–Green surrogate recovers the exact analytic energy-decay rate `4νk²` to ~1% on a 16×16 grid, with the error shrinking as the grid refines. See [`docs/navier-stokes.md`](docs/navier-stokes.md).

> 🧭 **Boundary:** finite discretizations and finite-time integrations—not Navier–Stokes regularity, global chaos, or continuum existence proofs.

---

## 📈 CurveRank Track — Riemann-adjacent spectral screening

```mermaid
flowchart LR
    OP["candidate operator<br/>xp · Dirac–Rindler · quantum graph"] --> TR["finite truncation"]
    TR --> EIG["certified eigenvalue enclosures"]
    Z["certified target-zero enclosures"] --> MM
    EIG --> MM["certified mismatch Mₙ"]
    MM --> SEP{"Mₙ ≥ threshold?"}
    SEP -->|yes| NEG["finite negative-result certificate"]
    SEP -->|no| FAIL["honest failure"]
    classDef neg fill:#fdeced,stroke:#c0392b,color:#111;
    class NEG,MM neg;
```

The current artifact rigorously rules out specified **finite truncations** under the displayed mismatch criterion. It does not prove or disprove the Riemann Hypothesis.

### Certified coverage — proportions with their parameters attached

`curverank-0002` asks the proportion-shaped version of the same question: of the first `k` zeros, how many are matched within a tolerance `τ` by a truncated candidate spectrum? Because a proportion is exactly the shape of claim that travels well and verifies badly, the lane reports a **pair of exact rational bounds** derived from interval enclosures — never a point estimate. A zero counts toward the lower bound only when *every* value in both enclosures is within `τ`; anything undecided at the working precision is charged to the upper bound.

```bash
foundry run curverank-0002-coverage
```

| `n` | certified coverage | covered / uncovered / undetermined | verdict |
|---|---|---|---|
| 16 | `[0.0000, 0.0000]` | 0 / 12 / 0 | `CERTIFIED_BELOW_THRESHOLD` |
| 24 | `[0.0833, 0.0833]` | 1 / 11 / 0 | `CERTIFIED_BELOW_THRESHOLD` |
| 32 | `[0.3333, 0.3333]` | 4 / 8 / 0 | `CERTIFIED_BELOW_THRESHOLD` |
| 40 | `[0.0000, 0.0000]` | 0 / 12 / 0 | `CERTIFIED_BELOW_THRESHOLD` |

Berry–Keating `xp`, first 12 zeros, `τ = 0.5`, comparison threshold `0.6725`. Coverage is **not monotone** in the truncation — 0%, then 33%, then 0% — which is the concrete reason a bare "X% matched" figure is not a result: the same operator family gives different percentages depending on a parameter the headline drops. The comparison threshold is an **input**, recorded in the certificate with an explicit `role` field so it cannot be reread later as a measurement. Each run also emits a Coq section per truncation, discharged by `lra` and closed with `Qed`.

Every screen runs the same counter over **structureless spectra of the same size** — uniform draws from seeded generators over the range spanned by the same zeros:

| `n` | operator coverage | null control (5 seeds) | beats null |
|---|---|---|---|
| 16 | `0.0000` | `[0.1667, 0.4167]` | **no** |
| 24 | `0.0833` | `[0.2500, 0.5000]` | **no** |
| 32 | `0.3333` | `[0.3333, 0.6667]` | **no** |
| 40 | `0.0000` | `[0.5000, 0.6667]` | **no** |

At every truncation the operator scores at or below what uniform noise of the same size scores, and the certificate carries `beats_null_control` beside the headline so the two numbers cannot be quoted apart. A coverage percentage with no null control is not weak evidence of spectral structure — it is no evidence at all.

- 📘 [`docs/curverank-coverage.md`](docs/curverank-coverage.md)
- 📘 [`docs/curverank-formal-proof.md`](docs/curverank-formal-proof.md)
- 📚 [`docs/riemann-operator-landscape.md`](docs/riemann-operator-landscape.md)
- 🖥️ [`docs/curverank-ibm-runbook.md`](docs/curverank-ibm-runbook.md)

> 🧭 **Boundary:** published density theorems about the proportion of nontrivial zeta zeros on the critical line are statements about the zeros of the zeta function. This track neither evaluates, reproduces, nor contradicts any of them — it measures spectral coverage by one truncated candidate operator at one tolerance. A negative certificate rules out that one finite truncation and is not evidence for or against the Riemann Hypothesis.

---

<a id="netgap"></a>
## 🛰️ NetGap Track — the exact core of a photonic quantum switch

Quantum networks need a switch that routes quantum information carried in photons from any input port to any output port **without measuring it** (a measurement would collapse the state). Thin-film-lithium-niobate (TFLN) photonic prototypes do this with a programmable mesh of electro-optic couplers plus encoding converters. NetGap keeps the exactly-computable part — the **unitary switch fabric** — and certifies that routing preserves quantum information.

| Device stage | Exact finite object | Certified statement |
|---|---|---|
| Non-blocking switch (any in → any out) | permutation/crossbar unitary on N modes | unitary; **all N! routings** realized |
| Realized by a coupler mesh | product of embedded 2×2 couplers (sorting network) | mesh reconstructs the fabric with error `0` |
| Switch without collapsing the state | the fabric is a **unitary channel** | inner products & norm preserved ⇒ **no information loss** (discharged Lean/Coq) |
| Encoding converters | conversion unitary `U`, `U†U = I` | **round-trip fidelity = 1** |
| Preserves coherence | routing = local unitary on the photon's subsystem | **entanglement invariant** — route one qubit of a Bell pair, `S = ln 2` unchanged |

```bash
foundry run netgap-0001-photonic-switch
foundry run netgap-smoke
```

**The network layer** builds the next rungs a real quantum network needs, each an exact finite core with its own certificate:

| ID | Primitive | Certified statement |
|---|---|---|
| `netgap-0002` | Clements/Reck decomposition | any programmable unitary → adjacent-coupler mesh, reconstructed to ~1e-16 |
| `netgap-0003` | Entanglement swapping (repeater primitive) | a Bell measurement entangles the outer pair — concurrence `1` for every outcome |
| `netgap-0004` | Heralded loss budget | success `η^k`, heralded fidelity `1`, **monotone** loss (discharged Lean/Coq) |
| `netgap-0005` | BB84 key rate | `r = 1 − 2h(Q) ≥ 0` below `Q ≈ 0.11` (discharged Lean/Coq) |

```bash
foundry run netgap-0002-clements
foundry run netgap-0003-entanglement-swap
foundry run netgap-0004-loss-budget
foundry run netgap-0005-qkd
```

**The noise layer** drops the idealization and models what a real link does — CPTP amplitude/phase/depolarizing channels — the honest bridge toward hardware:

| ID | Primitive | Certified statement |
|---|---|---|
| `netgap-0006` | Noise channels + quantum-advantage floor | `F_avg = (2F_e+1)/3` beats the classical `2/3` bound iff `F_e > ½` (discharged Lean/Coq) |
| `netgap-0007` | Entanglement distribution (lossy+noisy link) | exact singlet fraction / negativity / concurrence; **distillable** while `F > ½`, rate `~ η` (discharged Lean/Coq) |

```bash
foundry run netgap-0006-noise-channels
foundry run netgap-0007-entanglement-distribution
```

📖 [`docs/photonic-quantum-switch.md`](docs/photonic-quantum-switch.md)

> 🧭 **Boundary:** a finite, lossless, unitary linear-optics model — not a hardware device, a TFLN materials/electro-optic claim, a loss/noise/thermal chip model, or a full quantum-network protocol. It is the exact mathematical switch fabric such a device implements.

---

## 🧮 The certified gap — one formula for every certificate

Across every track above, each certified result turns out to be the **same mathematical
object**: the verified lower endpoint of a finite enclosure of an observable, held strictly
above an explicit floor. Name that functional the **certified gap**:

$$\mathrm{QG}(O, \beta) \;:=\; \mathrm{lower}(O) - \beta$$

where `lower(O)` is the *rigorous* lower bound of a finite enclosure `[low, high]` of an
observable `O`, and `β` is a declared floor or target. **A claim is certified exactly when
`QG > 0`.** The tracks differ only in what `O` and `β` are:

| Track | `O` — enclosed observable | `β` — floor | Certified statement |
|---|---|---|---|
| GaugeGap | `E₁ − E₀` (spectral gap) | `0` | finite gap is positive |
| CurveRank | minimum certified level spacing | `0` | spectrum is separated |
| FlowGap | energy-decay rate | `0` | finite dynamics dissipate |
| NetGap (advantage) | average channel fidelity | `2/3` | beats the classical floor |
| NetGap (security) | BB84 key rate `r = 1 − 2h(Q)` | `0` | key is secure |
| Physical limits | demonstrated margin | established bound | bound is respected with slack |

`quantumgap-0001` runs the program **end to end**: it pushes one representative observable
from every track through the *same* formula and reports each as a `(low, floor, gap, certified)`
row, alongside one generic discharged Lean 4 / Coq proof that `low ≥ β + m ⇒ QG ≥ m` (no holes).

```bash
foundry run quantumgap-0001-unified
```

```
[GaugeGap ]  Z2 chain spectral gap            QG = +0.0235   CERT
[GaugeGap ]  SU(3) single-plaquette gap       QG = +1.0265   CERT
[CurveRank]  xp minimum certified spacing     QG = +1.8789   CERT
[FlowGap  ]  Taylor–Green energy-decay rate   QG = +3.1254   CERT
[NetGap   ]  depolarizing channel fidelity    QG = +0.2833   CERT
[NetGap   ]  BB84 secure key rate             QG = +0.4272   CERT
[Limits   ]  Landauer two-bit erasure margin  QG = +0.6931   CERT
```

> 🧭 **Boundary:** the certified gap is a *unifying bookkeeping functional over verified finite
> enclosures*. It makes the repository's existing certificates one formula; it is **not new
> physics** and proves nothing beyond each underlying finite certificate. Every row keeps its
> own track's claim boundary (finite-system, toy, or established-bound).

---

## 🧩 Honest-by-construction DSLs

| DSL | First-class semantic | Claim form | Backed by | Fails when |
|---|---|---|---|---|
| **Spectra** | certification | `assert separated(...)` | interval evidence + certificate | separation cannot be certified |
| **Verdict** | evidence | `assert score(...) >= threshold` | logged reproducible evaluation | the evaluation misses its bar |

```bash
python scripts/run_spectra.py examples/curverank_screen.spectra
python scripts/run_verdict.py examples/sentiment_f1.verdict
```

---

## 🏗️ One Foundry workflow

Every supported invocation surface converges on `config/foundry.yaml`, sorted fragments in `config/foundry.d/`, and the `foundry` CLI. Make, CI, and Docker delegate to those IDs rather than maintaining their own scientific parameters.

```mermaid
flowchart TB
    CFG["config/foundry.yaml<br/>+ config/foundry.d/*.yaml"] --> CLI["foundry CLI"]
    MK["Makefile"] --> CLI
    CI["GitHub Actions"] --> CLI
    DK["Docker Compose"] --> CLI
    CLI --> REG["registered track + hypothesis"]
    REG --> RUN["deterministic finite run"]
    RUN --> AUD["claim-boundary + maturity gates"]
    AUD --> ART["hashed results + proofpack + reviewer packet"]
```

The fragment loader is deterministic and fails closed if two files declare the same unit or group ID.

Three validated registries sit on top of that single source of truth:

- `src/gaugegap/hypothesis_registry.py` loads and validates every `hypotheses/*.yaml` (plus the legacy JSON record), failing closed on a missing track or an id that disagrees with its filename;
- `src/gaugegap/unified_registry.py` builds a track-agnostic `TrackSpec` registry from the canonical Foundry configuration and rejects missing units, duplicates, or unknown group references;
- `src/gaugegap/unified_orchestrator.py` threads a registered finite run through the shared stages, and `scripts/check_deep_boil_registry.py` resolves the whole graph as a fast gate.

📐 [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)

---

## 🚀 Run the Foundry

### Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
```

### Discover and run registered experiments

```bash
foundry list
foundry run foundry-experience-v2
foundry run lagrangian-forge
foundry run anomaly-forge
foundry run anomaly-forge-experience
foundry run search-forge
foundry run symbolic-search-lab
foundry run quantum-reality-forges
foundry run topology-entanglement-forges
foundry run brainsnn-showcase
foundry run foundry-experience
foundry run infogap-0001-no-hiding
foundry run deep-boil-smoke
foundry run deep-boil-0001
foundry run deep-boil-all
foundry run gaugegap-0002
foundry run flowgap-0001
foundry run flowgap-0002-rossler
foundry run curverank-0001
foundry audit
foundry proofpack
```

### One-command workflows

```bash
make smoke
make audit
make experience
make deep-boil
make attractor-forge
make proofpack
make reviewer-packet
```

### CurveRank reproduction and quantum lanes

```bash
make curverank-formal
make curverank-ibm
make curverank-hardware
make curverank
```

Provider hardware remains optional and credential-gated. No command submits to external quantum hardware by default.

### Docker

```bash
docker compose up
docker compose --profile gaugegap up gaugegap-track
docker compose --profile flowgap up flowgap-track
docker compose --profile curverank up curverank-track
```

---

## 🧾 Lean forge — the machine-checked layer

Rung 7 of the ladder below is "formalize the exact bounded statement". This is
where that happens, and it is a hard gate rather than a claim: a node counts as
verified only when the **Lean kernel** accepts it. There is no simulated proof
mode in `scripts/run_lean_forge.py`, and `dag.json` carries no status field at
all — status is something `lake build` produces, never something a file asserts
about itself.

**44 nodes, five tracks**, in [`formal/lean/`](formal/lean/):

| Track | Nodes | What it establishes | Blueprint |
|---|---|---|---|
| `anomaly-forge` | A01–A17 | hypercharge is fixed up to scale by anomaly cancellation and Yukawa gauge invariance, for a declared chiral inventory — and node `A08` records that this **fails** once a right-handed neutrino is admitted, where the solution space becomes the two-dimensional span of `Y` and `B−L` | [`blueprint-anomaly-uniqueness.md`](docs/blueprint-anomaly-uniqueness.md) |
| `infogap-no-hiding` | B01–B07 | second-prover check of [`formal/infogap/no_hiding_finite.v`](formal/infogap/no_hiding_finite.v) | [`blueprint-no-hiding-lean.md`](docs/blueprint-no-hiding-lean.md) |
| `hadamard-gram` | C01–C08 | second-prover check of [`formal/hadamard/gram_identity.v`](formal/hadamard/gram_identity.v) | [`blueprint-hadamard-gram-lean.md`](docs/blueprint-hadamard-gram-lean.md) |
| `gaugegap-variational` | D01–D05 | the Courant–Fischer step the emitted bracket certificates had been *assuming* as `variational_upper` | [`blueprint-variational-bound.md`](docs/blueprint-variational-bound.md) |
| `landauer-reversibility` | E01–E07 | which finite gates destroy information, exactly how much, and what carrying the inputs forward buys | [`blueprint-reversibility-lean.md`](docs/blueprint-reversibility-lean.md) |

Two of those tracks are not transliterations of existing Coq. `gaugegap-variational`
**removes an assumption**: `results/certified-bracket/bracket_E0.lean` rested on
three axioms, one of which was a theorem in disguise; the kernel now checks it.
`landauer-reversibility` **supplies an input**: `gaugegap.quantum.landauer`
computes an energy from an entropy, and the entropy — `H(X | Y) = (3/4) log₂ 3`
for a uniform `AND`, exactly, as a rational combination of prime logarithms
rather than a float — now comes from a machine-checked count.

Every node also has an exact Python mirror in `src/gaugegap/*_theorem.py`
(composed by `src/gaugegap/lean_mirror.py`), restating it over `Fraction` or by
exhaustion over the whole finite domain. The mirror is a cross-check on the
*statements* — it catches a Lean theorem that is true but says the wrong thing —
and is explicitly **not** a substitute for the kernel.

```bash
cd formal/lean && lake exe cache get && lake build   # the kernel check
python scripts/run_lean_forge.py --require-verified  # exits nonzero without it
```

The report lands in `results/lean-forge/lean_forge_report.json`, and CI commits it
**on the default branch only**, after Lean has accepted every node. What
accounting looks like when it is honest: `scripts/build_formal_registry.py`
separates holes (`sorry`) from *assumed facts* (a propositional `axiom`) from
*opaque constants* (`axiom E : ℝ`, which assumes nothing), because 16 artifacts
in this repository are hole-free while still resting on assumptions, and counting
those as established would be the exact failure mode this repository exists to
avoid.

---

## 🧭 Verification ladder

Claims climb only after the rung below holds:

```mermaid
flowchart TD
    H["1 · register a finite hypothesis<br/>and explicit kill criteria"] --> EX["2 · deterministic classical baseline"]
    EX --> CMP["3 · compare independent implementations"]
    CMP --> CONV["4 · convergence / residual / interval checks"]
    CONV --> SIM["5 · optional noiseless and noisy simulation"]
    SIM --> HW["6 · optional hardware only after local checks"]
    HW --> FORMAL["7 · formalize the exact bounded statement<br/>Lean forge · kernel-checked"]
    FORMAL --> PUB["8 · publish reproducible artifacts<br/>with scope stated"]
    classDef gate fill:#eef6ff,stroke:#0969da,color:#111;
    class H,EX,CMP,CONV,SIM,HW,FORMAL,PUB gate;
```

Backend order:

```mermaid
flowchart LR
    A["local exact computation"] --> B["independent numerical replica"]
    B --> C["interval / residual checks"]
    C --> D["simulator"]
    D --> E["optional provider hardware"]
    E --> F["independent expert review"]
```

---

## 📂 Repository layout

```text
config/         canonical Foundry units and modular fragments
docs/           architecture, methods, boundaries, and runbooks
formal/         Coq certificates and the Lean 4 + Mathlib node DAG
hypotheses/     registered finite-system hypotheses
scripts/        reproducible experiment and interface entry points
src/gaugegap/   scientific modules, DSLs, rigorous kernels, providers
site/           generated dependency-free Foundry Experience bundle
tests/          unit, regression, numerical, and smoke coverage
figures/        experience previews, attractors, weight diagrams, galleries
results/        small checked-in finite baseline artifacts
examples/       Spectra and Verdict programs
```

---

## 🧱 Claim boundary

Good language:

> finite-system benchmark · finite-time numerical evidence · local screening artifact · bounded formal statement · candidate negative result requiring independent review · prototype scaffold · canonical symbolic catalog · tree-level algebraic relation

Language this project does not earn:

> continuum Yang–Mills mass-gap proof · nonperturbative Standard Model construction · proof of the Riemann Hypothesis · formal proof of a global strange attractor from a plot · hardware result as mathematical proof · faster-than-light communication · proof of completed fractal topology · Millennium Prize resolution

The project becomes more credible by making the evidence **more explorable without making the claims larger**: the experience invites investigation, while the equations, manifests, tests, hashes, audits, and certificates show exactly what every scene does—and does not—establish.

---

## 🪞 Superformula track — parametric depth conditioning

A finite, reproducible pipeline from **Gielis superformula parameters** to generative imagery: the formula is rasterized to a vectorized z-buffer **depth map**, which conditions **FLUX.1 [dev]** through a depth ControlNet, and the resulting stills seed **Wan 2.2 i2v** drift loops. The track ships the ComfyUI node, single-shape and batch runners (with a self-healing remote-tunnel client), the ComfyUI graph, and example artifacts — four sculptures with still + motion, plus a combined reel.

Everything lives in [`superformula/`](superformula/README.md); example outputs are **research/demo artifacts** produced with FLUX.1 [dev] (non-commercial license).

> 🧪 **Track claim boundary:** a parametric-conditioning pipeline demonstration. No claims about aesthetic quality, system comparison, or benchmark superiority.

---

## 📚 Documentation index

- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — unified Foundry architecture
- [`docs/certified-gap.md`](docs/certified-gap.md) — the certified gap, the one formula unifying every track's certificate
- [`docs/foundry-experience.md`](docs/foundry-experience.md) — fifteen-scene audiovisual interface, scientific substrate, and boundaries
- [`docs/lagrangian-forge.md`](docs/lagrangian-forge.md) — Standard Model catalog, graph, controls, and audits
- [`docs/anomaly-forge.md`](docs/anomaly-forge.md) — exact charge consistency, solver assumptions, interactive views, and claim boundaries
- [`docs/search-forge.md`](docs/search-forge.md) — certified pathfinding, scientific search spaces, symbolic controls, and boundaries
- [`docs/no-hiding-theorem.md`](docs/no-hiding-theorem.md) — exact finite quantum no-hiding theorem and its discharged certificate
- [`docs/uqt-forge.md`](docs/uqt-forge.md) — UQT-inspired finite algebra known-answer and reversibility controls
- [`docs/compactification-forge.md`](docs/compactification-forge.md) — compact hidden-dimension toy spectra and boundaries
- [`docs/perception-forge.md`](docs/perception-forge.md) — Hoffman-inspired finite fitness-interface simulations
- [`docs/menger-sponge-forge.md`](docs/menger-sponge-forge.md) — finite Menger sponge topology/fractal stage benchmark
- [`docs/entanglement-forge.md`](docs/entanglement-forge.md) — finite Bell-state CHSH and no-signaling benchmark
- [`docs/brainsnn-foundry-bridge.md`](docs/brainsnn-foundry-bridge.md) — BrainSNN-facing research showcase bridge and boundaries
- [`docs/end-of-day-integration-2026-06-26.md`](docs/end-of-day-integration-2026-06-26.md) — complete integration inventory
- [`docs/deep-boil-verification.md`](docs/deep-boil-verification.md) — cross-track verification checkpoint
- [`docs/roadmap-prize-impact.md`](docs/roadmap-prize-impact.md) — finite-system-first high-impact research roadmap
- [`docs/attractor-forge.md`](docs/attractor-forge.md) — nonlinear-dynamics evidence ladder
- [`docs/navier-stokes.md`](docs/navier-stokes.md) — Navier–Stokes terms mapped to FlowGap code and the 2D surrogate
- [`docs/photonic-quantum-switch.md`](docs/photonic-quantum-switch.md) — the exact unitary core of a photonic quantum switch (NetGap)
- [`docs/physical-limits-web.md`](docs/physical-limits-web.md) — physical-limits synthesis
- [`docs/inference-traps.md`](docs/inference-traps.md) — exact decision-theory demonstrations
- [`docs/epistemics-and-claim-boundaries.md`](docs/epistemics-and-claim-boundaries.md) — why boundaries matter
- [`docs/solution-gap-audit.md`](docs/solution-gap-audit.md) — honest gaps to stronger claims
- [`docs/agent-work-orders.md`](docs/agent-work-orders.md) — execution-ready hardening work
- [`docs/curverank-formal-proof.md`](docs/curverank-formal-proof.md) — finite spectral separation theorem
- [`docs/blueprint-anomaly-uniqueness.md`](docs/blueprint-anomaly-uniqueness.md) — hypercharge uniqueness, and where it fails
- [`docs/blueprint-no-hiding-lean.md`](docs/blueprint-no-hiding-lean.md) — the no-hiding identities, second-prover
- [`docs/blueprint-hadamard-gram-lean.md`](docs/blueprint-hadamard-gram-lean.md) — the Gram identity the verifier executes
- [`docs/blueprint-variational-bound.md`](docs/blueprint-variational-bound.md) — the assumption removed from the bracket certificates
- [`docs/blueprint-reversibility-lean.md`](docs/blueprint-reversibility-lean.md) — what Landauer's bound is applied to, and three bridges that do not hold
- [`formal/lean/README.md`](formal/lean/README.md) — the Lean project, its pinned toolchain, and its gate
- [`superformula/README.md`](superformula/README.md) — Gielis superformula depth-conditioning pipeline, runners, and examples
- [`docs/spectra-language.md`](docs/spectra-language.md) and [`docs/verdict-language.md`](docs/verdict-language.md)

## License

Apache-2.0.
