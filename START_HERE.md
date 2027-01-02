# Start here

A short path from a fresh clone to a first verified result. It needs Python 3.10 or newer, and no quantum-hardware account or API key.

## 1. Install

```bash
git clone https://github.com/XioAISolutions/gaugegap-foundry.git
cd gaugegap-foundry
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
```

From the packaged download instead of a clone:

```bash
pip install gaugegap_foundry-0.1.0-py3-none-any.whl
```

The wheel installs the `foundry` command and the library, but not the `config/`, `scripts/` or `hypotheses/` folders the experiments use. From a clone, `foundry --config config/foundry.yaml list` works with the wheel install; otherwise use a clone.

## 2. Check the install

```bash
foundry list              # every registered experiment, with its track and status
python -m pytest -q       # full suite; about 6 minutes on a laptop
foundry audit             # claim-boundary and research-maturity audits
```

## 3. Run a first experiment

```bash
foundry run anomaly-forge        # exact rational anomaly-cancellation checks
foundry run gaugegap-0002        # finite Z2 plaquette sweep
foundry run foundry-experience -- --output-dir out/experience --preview out/experience.svg
```

`foundry-experience` writes a self-contained `index.html` you can open in a browser. The same interface is online at <https://xioaisolutions.github.io/gaugegap-foundry/foundry-experience/>.

## 4. Read the claim boundary before quoting any result

Every track reports finite, reproducible computations. The repository does not claim a continuum Yang-Mills mass-gap proof, a proof of the Riemann Hypothesis, or a solution to any Millennium Prize problem. See [Claim boundary](README.md#-claim-boundary).

## Known rough edges

- `QUICKSTART.md` describes a one-day quantum-hardware path. Its `scripts/run_gaugegap_complete.py --emulator-only` example uses a flag the script does not accept (use `--no-hardware`), and with `--sizes 4,6` or `--sizes 4` the run currently stops with `dense exact Hamiltonian would require 13 qubits; max_qubits is 12`. It still writes summary files and exits with code 1. Use the `foundry run` commands above for a first run.
- `QUICKSTART.md` refers to `scripts/visualize_results.py` and `scripts/generate_report.py`, which are not in the repository.
- Quantum hardware runs are optional, need provider credentials, and can cost money. Nothing submits to hardware by default.
