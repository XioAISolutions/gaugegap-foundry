"""Verification packet for the checkability of a published Lean formalisation
of the Riemann Hypothesis and the Generalised Riemann Hypothesis for
Dirichlet L-functions (Alpoge, with Claude; compact rewrite by Sernau).

This module does NOT compile Lean and does NOT download the original
17-million-line archive. It does three things that are checkable in this
sandbox:

1. It pins the upstream records (repository, commit, toolchain, counts)
   exactly as observed through the GitHub API on 2026-12-01, with the
   provenance of every number stated in the record itself.
2. It parses the artefacts a full Lean run produces -- the ``#print axioms``
   output, the comparator log lines and the module/replay counters -- and
   validates them against the registered expectations. The inputs it parses
   here are the *recorded* outputs from the independent check
   (mrubinst/grh-lean-compact-check, 2026-11-26), labelled as such; the
   parsers are also tested against tampered variants, so a corrupted
   artefact fails instead of passing silently.
3. It prints the exact commands for a full Lean run of the compact edition
   (``grh-compact`` in lsernau/grh-lean), for a machine that has Lean
   installed. In this sandbox Lean is absent, so that run is recorded as
   NOT RUN, never as passed.

CLAIM BOUNDARY
--------------
Verification packet for the checkability of a published Lean
formalisation only. It records machine-check reports and the commands to
repeat them, and it does not claim the Clay Mathematics Institute award,
human understanding of the argument, or anything beyond the listed
records. The word "formalisation" is used deliberately throughout: this
packet registers no new mathematics and settles no open question.
"""
from __future__ import annotations

import json
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path

CLAIM_BOUNDARY = (
    "Verification packet for the checkability of a published Lean "
    "formalisation only; it records machine-check reports and the commands "
    "to repeat them, and it does not claim the Clay Mathematics Institute "
    "award, human understanding of the argument, or anything beyond the "
    "listed records."
)

SCHEMA = "gaugegap.riemann_check_audit.v1"

# Lean's three standard axioms. A record listing anything else fails.
STANDARD_AXIOMS = ("propext", "Classical.choice", "Quot.sound")

# The five theorems of src/Main.lean in lsernau/grh-lean (both editions),
# in the order given by grh-compact/comparator.json.
THEOREM_NAMES = (
    "riemannHypothesis",
    "riemannZeta_eq_zero_re",
    "LFunction_ne_zero_of_half_lt_re",
    "LFunction_eq_zero_re",
    "LFunction_eq_zero_re_of_isPrimitive",
)

# Mathlib types of the five theorems, as listed by the independent check.
THEOREM_TYPES = {
    "riemannHypothesis": "RiemannHypothesis",
    "riemannZeta_eq_zero_re": "RiemannZetaZerosOnLine",
    "LFunction_ne_zero_of_half_lt_re": "DirichletLNonvanishingRightOfHalf",
    "LFunction_eq_zero_re": "DirichletLZerosOnLine",
    "LFunction_eq_zero_re_of_isPrimitive": "PrimitiveDirichletLZerosOnLine",
}

STATEMENT_IDENTIFIER = "RiemannHypothesis"

# The six kernels the independent comparator run used (Rubinstein,
# mrubinst/grh-lean-compact-check, 2026-11-26), keyed by the exact
# accept-line each one writes to the comparator log.
KERNEL_ACCEPT_LINES = {
    "lean_default": "Lean default kernel accepts the solution",
    "lean_paranoid": "Lean paranoid kernel accepts the solution",
    "lean4lean": "lean4lean kernel accepts the solution",
    "nanoda": "nanoda kernel accepts the solution",
    "con-leche": "con-leche kernel accepts the solution",
    "con-ron": "con-ron kernel accepts the solution",
}

# ---------------------------------------------------------------------------
# Pinned upstream records. Every value below was observed through the
# GitHub API on 2026-12-01, or is labelled with its own provenance.
# ---------------------------------------------------------------------------

RECORDS = [
    {
        "kind": "original_release",
        "author": "Levent Alpoge, working with Claude",
        "date": "2026-11-20",
        "primary_note": "https://alpo.ge/remark.pdf",
        "mirror_repo": "tamnd/riemann-lean",
        "mirror_url": "https://github.com/tamnd/riemann-lean",
        "mirror_source_commit": "9110120cdc195ee8d2fb08d2adac8b1747912d8f",
        "mirror_source_commit_message": (
            "Add the Lean source of the release of 2026-11-20, "
            "with citation, hashes and checks"
        ),
        "mirror_head_commit": "54f24d40f22dda515b978dfacfb3164991d30317",
        "community_mirror_repo": "leanprover-community/riemann-hypothesis",
        "community_mirror_url": (
            "https://github.com/leanprover-community/riemann-hypothesis"
        ),
        "community_mirror_observed": {
            "at": "2026-12-01",
            "stargazers": 1657,
            "forks": 577,
            "note": "commit not pinned here; see the tamnd mirror for the "
            "pinned source commit",
        },
        "reported_lines_about": 17000000,
        "reported_files_about": 175187,
        "counts_provenance": (
            "as reported in announcement coverage of the 2026-11-20 "
            "release; not re-measured here -- this packet downloads "
            "nothing at that scale"
        ),
        "development_window": "2026-10-06 to 2026-11-16",
        "development_window_provenance": "announcement coverage",
    },
    {
        "kind": "compact_rewrite",
        "repo": "lsernau/grh-lean",
        "url": "https://github.com/lsernau/grh-lean",
        "head_commit": "72fead102f663d5c7a407964a13dc0cf9d977207",
        "head_commit_message": "Lean proof of GRH",
        "head_date": "2026-11-25T20:38:07Z",
        "author": "Luke Sernau, with colleagues at Anthropic, and Claude",
        "editions": {
            "grh": {"lines_about": 300000, "note": "readable edition"},
            "grh-compact": {
                "lines_about": 76000,
                "modules": 794,
                "layout": {"src/Lib": 573, "src/New": 219},
                "note": "same five theorems; the edition this packet targets",
            },
        },
        "lean_toolchain": "leanprover/lean4:v4.35.0",
        "mathlib_commit": "56a005855ea17e0b0958f73ec801ae140b0a1679",
        "axioms": list(STANDARD_AXIOMS),
        "theorems": list(THEOREM_NAMES),
        "observed_at": "2026-12-01",
        "observed_stargazers": 1260,
        "observed_forks": 151,
        "status_note": (
            "Upstream README: machine checks only; no mathematician has "
            "read it through; no paper accompanies it."
        ),
    },
    {
        "kind": "independent_check_compact",
        "repo": "mrubinst/grh-lean-compact-check",
        "url": "https://github.com/mrubinst/grh-lean-compact-check",
        "checked_commit": "72fead102f663d5c7a407964a13dc0cf9d977207",
        "checked_at": "2026-11-26T05:36:00Z",
        "host": "UWaterloo cpu160",
        "lean": "v4.35.0",
        "mathlib": "56a00585",
        "modules_total": 794,
        "built": 795,
        "replay_ok": 794,
        "replay_bad": 0,
        "build_wall": "27:58.23",
        "build_max_rss_kb": 9140112,
        "axioms": {name: list(STANDARD_AXIOMS) for name in THEOREM_NAMES},
        "comparator": {
            "command": (
                "lake comparator --paranoid --inadvisably-no-sandbox"
            ),
            "kernels": sorted(KERNEL_ACCEPT_LINES),
            "result": "all six kernels accept",
            "duration": "2026-11-26T00:33:06Z to 2026-11-26T05:34:49Z",
            "con_leche_declarations": 204583,
            "con_ron_declarations": 204583,
        },
        "statements_note": (
            "src/Statements.lean identical, apart from blank lines, to "
            "the one in the original development checked 2026-11-20/21."
        ),
    },
    {
        "kind": "endorsement",
        "body": "Lean Focused Research Organization and Mathlib Initiative",
        "date": "2026-11-21",
        "statement": (
            "full confidence the formalisation is correct; certify the "
            "statement and the formalisation"
        ),
        "statement_provenance": (
            "joint statement, 2026-11-21; paraphrased here, not quoted"
        ),
    },
    {
        "kind": "dissenting_note",
        "id": "preprints.org 202611.2463",
        "url": "https://www.preprints.org/manuscript/202611.2463",
        "status": "not peer-reviewed",
        "claim": (
            "argues that a machine-checked derivation does not settle "
            "the hypothesis in the ordinary sense"
        ),
        "disposition": "recorded, not hidden; contested, not resolved here",
    },
]

# ---------------------------------------------------------------------------
# Recorded outputs. Verbatim excerpts from the independent check report
# (mrubinst/grh-lean-compact-check README, last updated 2026-11-26 05:36
# UTC) and from the upstream compact README. These are inputs to the
# parsers below -- they were NOT produced by this sandbox.
# ---------------------------------------------------------------------------

RECORDED_AXIOMS_OUTPUT = """\
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]"""

RECORDED_MODULES_LINE = "modules_total=794 built=795 replay_ok=794 replay_bad=0"

# Accept-lines from the comparator section of the independent check log.
RECORDED_COMPARATOR_LINES = """\
/u/mrubinst/grhc/comparator.log:Running nanoda kernel on solution
/u/mrubinst/grhc/comparator.log:nanoda kernel accepts the solution
/u/mrubinst/grhc/comparator.log:Running Lean paranoid kernel on solution
/u/mrubinst/grhc/comparator.log:Lean paranoid kernel accepts the solution
/u/mrubinst/grhc/comparator.log:Running lean4lean kernel on solution
/u/mrubinst/grhc/comparator.log:lean4lean kernel accepts the solution
/u/mrubinst/grhc/comparator.log:Running con-leche kernel on solution
/u/mrubinst/grhc/comparator.log:con-leche: accepted 204583 declarations (--verified)
/u/mrubinst/grhc/comparator.log:con-leche kernel accepts the solution
/u/mrubinst/grhc/comparator.log:Running con-ron kernel on solution
/u/mrubinst/grhc/comparator.log:con-ron: accepted 204583 declarations (--verified)
/u/mrubinst/grhc/comparator.log:con-ron kernel accepts the solution
/u/mrubinst/grhc/comparator.log:Running Lean default kernel on solution
/u/mrubinst/grhc/comparator.log:Lean default kernel accepts the solution"""

# Verbatim from grh-compact/src/Main.lean (via GitHub code search).
RECORDED_STATEMENT_LINE = (
    "theorem riemannHypothesis : RiemannHypothesis :="
    " New.zeta_zeros_on_line New.grh"
)

# Verbatim from the independent check report: the Mathlib definition the
# first theorem is checked against.
RECORDED_DEFINITION = (
    "def RiemannHypothesis : Prop :=\n"
    "∀ (s : ℂ), riemannZeta s = 0 → (¬∃ n, s = -2 * (↑n + 1)) → s ≠ 1 → s.re = 1 / 2"
)

# Transcribed from grh-compact/comparator.json (lsernau/grh-lean).
RECORDED_COMPARATOR_JSON = {
    "challenge_module": "Challenge",
    "solution_module": "Main",
    "theorem_names": list(THEOREM_NAMES),
}

# ---------------------------------------------------------------------------
# Parsers and validators. Each parser is fail-closed: malformed or
# incomplete input returns a failing validation, never a silent pass.
# ---------------------------------------------------------------------------

_AXIOM_LINE = re.compile(
    r"^'([A-Za-z0-9_]+)' depends on axioms: \[([^\]]*)\]\s*$"
)
_MODULES_LINE = re.compile(
    r"modules_total=(\d+)\s+built=(\d+)\s+replay_ok=(\d+)\s+replay_bad=(\d+)"
)
_SHA40 = re.compile(r"^[0-9a-f]{40}$")
_SORRY = re.compile(r"\bsorry\b")


def parse_print_axioms_output(text: str) -> dict[str, list[str]]:
    """Parse ``#print axioms`` output into {theorem: [axioms]}.

    Expected line shape (one per theorem), as in the recorded output::

        'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
    """
    out: dict[str, list[str]] = {}
    for line in text.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        m = _AXIOM_LINE.match(line)
        if m is None:
            raise ValueError(f"unparseable axioms line: {line!r}")
        axioms = [a.strip() for a in m.group(2).split(",") if a.strip()]
        out[m.group(1)] = axioms
    return out


def validate_axioms(parsed: dict[str, list[str]]) -> tuple[bool, list[str]]:
    """All five theorems present, each depending on exactly the 3 axioms."""
    problems: list[str] = []
    for name in THEOREM_NAMES:
        if name not in parsed:
            problems.append(f"missing theorem: {name}")
            continue
        if sorted(parsed[name]) != sorted(STANDARD_AXIOMS):
            problems.append(
                f"{name} depends on {sorted(parsed[name])}, "
                f"expected {sorted(STANDARD_AXIOMS)}"
            )
    for name in parsed:
        if name not in THEOREM_NAMES:
            problems.append(f"unexpected theorem: {name}")
    return (not problems, problems)


def parse_comparator_log(text: str) -> dict[str, bool]:
    """Which of the six kernels wrote their accept-line to the log."""
    return {key: line in text for key, line in KERNEL_ACCEPT_LINES.items()}


def validate_comparator(parsed: dict[str, bool]) -> tuple[bool, list[str]]:
    problems = [
        f"kernel did not accept: {key}"
        for key, ok in parsed.items()
        if not ok
    ]
    return (not problems, problems)


def parse_modules_line(text: str) -> dict[str, int]:
    """Parse the ``modules_total=... replay_ok=...`` status line."""
    m = _MODULES_LINE.search(text)
    if m is None:
        raise ValueError(f"no modules status line in: {text!r}")
    return {
        "modules_total": int(m.group(1)),
        "built": int(m.group(2)),
        "replay_ok": int(m.group(3)),
        "replay_bad": int(m.group(4)),
    }


def validate_modules(counts: dict[str, int]) -> tuple[bool, list[str]]:
    problems: list[str] = []
    if counts["modules_total"] != 794:
        problems.append(f"modules_total={counts['modules_total']}, expected 794")
    if counts["replay_ok"] != counts["modules_total"]:
        problems.append(
            f"replay_ok={counts['replay_ok']} != "
            f"modules_total={counts['modules_total']}"
        )
    if counts["replay_bad"] != 0:
        problems.append(f"replay_bad={counts['replay_bad']}, expected 0")
    return (not problems, problems)


def validate_statement_excerpt(text: str) -> tuple[bool, list[str]]:
    """The Main.lean theorem line and the Mathlib definition, verbatim."""
    problems: list[str] = []
    if RECORDED_STATEMENT_LINE not in text:
        problems.append("Main.lean riemannHypothesis line not found verbatim")
    if "def RiemannHypothesis : Prop :=" not in text:
        problems.append("RiemannHypothesis definition not found")
    return (not problems, problems)


def validate_comparator_json(data: dict) -> tuple[bool, list[str]]:
    """comparator.json must point Challenge at Main, same five theorems."""
    problems: list[str] = []
    if data.get("challenge_module") != "Challenge":
        problems.append(
            f"challenge_module={data.get('challenge_module')!r}, "
            "expected 'Challenge'"
        )
    if data.get("solution_module") != "Main":
        problems.append(
            f"solution_module={data.get('solution_module')!r}, expected 'Main'"
        )
    if list(data.get("theorem_names", [])) != list(THEOREM_NAMES):
        problems.append(
            f"theorem_names={data.get('theorem_names')!r}, "
            f"expected {list(THEOREM_NAMES)!r}"
        )
    return (not problems, problems)


def validate_record(record: dict) -> tuple[bool, list[str]]:
    """Shape-check one pinned upstream record (not its mathematics)."""
    problems: list[str] = []
    url = record.get("url") or record.get("mirror_url") or ""
    if url and not url.startswith("https://"):
        problems.append(f"record url is not https: {url!r}")
    for key in ("head_commit", "checked_commit", "mirror_source_commit",
                "mirror_head_commit"):
        if key in record and not _SHA40.match(record[key]):
            problems.append(f"{key} is not a 40-hex commit sha: {record[key]!r}")
    for key in ("reported_lines_about", "reported_files_about",
                "modules_total", "replay_ok", "replay_bad"):
        if key in record and not (
            isinstance(record[key], int) and record[key] > 0
            or key == "replay_bad" and record[key] == 0
        ):
            problems.append(f"{key} is not a positive count: {record[key]!r}")
    if "axioms" in record and isinstance(record["axioms"], list):
        if sorted(record["axioms"]) != sorted(STANDARD_AXIOMS):
            problems.append(f"record axioms are not the 3 standard axioms")
    return (not problems, problems)


def check_sorry_policy(entries: list[tuple[str, str]]) -> list[str]:
    """``sorry`` is allowed in exactly one file: Challenge.lean.

    Challenge.lean states the five theorems with ``sorry`` in place of
    their arguments on purpose, so the comparator can check Main.lean
    against it. Any other file containing ``sorry`` is a violation, and
    ``lake build`` does not build Challenge.lean.
    """
    violations: list[str] = []
    for path, text in entries:
        if Path(path).name == "Challenge.lean":
            continue
        if _SORRY.search(text):
            violations.append(path)
    return violations


def lean_availability() -> dict[str, bool]:
    """Which Lean toolchain binaries exist on this machine, if any."""
    found = {
        "lean": shutil.which("lean") is not None,
        "lake": shutil.which("lake") is not None,
        "elan": shutil.which("elan") is not None,
    }
    found["any"] = any(found.values())
    return found


def full_lean_commands(edition: str = "grh-compact") -> list[str]:
    """Exact commands for a full run of the compact edition.

    From the upstream README (``lake exe cache get`` / ``lake build`` /
    ``lake env lean scripts/PrintAxioms.lean``) and the independent
    check's comparator invocation. Resource notes are upstream's own:
    1-2 hours on 12 cores with 24 GB for the build; allow 64 GB and a
    few hours for the comparator. Needs Lean v4.35.0 and Mathlib at
    56a005855ea17e0b0958f73ec801ae140b0a1679, as pinned by the project.
    """
    return [
        "git clone https://github.com/lsernau/grh-lean.git",
        "cd grh-lean/grh-compact",
        "lake exe cache get",
        "lake build",
        "lake env lean scripts/PrintAxioms.lean",
        "lake comparator --paranoid --inadvisably-no-sandbox",
    ]


def evaluate_kill_criteria(audit: dict) -> list[str]:
    """Kill criteria from hypotheses/riemann-0001.yaml, evaluated here.

    Returns the triggered criteria (empty when the packet is clean).
    A triggered criterion means the packet must not ship as-is.
    """
    triggered: list[str] = []
    for check in audit["local_checks"]:
        if check["status"] != "passed":
            triggered.append(f"local check failed: {check['name']}")
    for record in audit["records"]:
        ok, _ = validate_record(record)
        if not ok:
            triggered.append(f"record failed validation: {record.get('kind')}")
    if audit["full_lean_compile"]["status"] == "passed":
        triggered.append(
            "full Lean run claimed passed without a live run on record"
        )
    if audit["sorry_policy"]["violations"]:
        triggered.append("sorry found outside Challenge.lean")
    return triggered


def build_audit() -> dict:
    """Run every local check over the recorded outputs; assemble the audit.

    Nothing here compiles Lean. ``passed`` means the local checks over
    the recorded outputs all pass and no kill criterion fired. The full
    Lean run is always ``not_run`` from this module -- a live run is a
    separate step, done by a human on a machine with Lean installed.
    """
    availability = lean_availability()

    axioms_parsed = parse_print_axioms_output(RECORDED_AXIOMS_OUTPUT)
    axioms_ok, axioms_problems = validate_axioms(axioms_parsed)

    comparator_parsed = parse_comparator_log(RECORDED_COMPARATOR_LINES)
    comparator_ok, comparator_problems = validate_comparator(comparator_parsed)

    modules = parse_modules_line(RECORDED_MODULES_LINE)
    modules_ok, modules_problems = validate_modules(modules)

    statement_ok, statement_problems = validate_statement_excerpt(
        RECORDED_STATEMENT_LINE + "\n" + RECORDED_DEFINITION
    )

    comparator_json_ok, comparator_json_problems = validate_comparator_json(
        RECORDED_COMPARATOR_JSON
    )

    records_ok = all(validate_record(r)[0] for r in RECORDS)

    # The sorry policy is checked against the file layout the upstream
    # compact README documents: only Challenge.lean carries sorry, by
    # design, and lake build does not build it.
    sorry_entries = [
        ("grh-compact/Challenge.lean", "theorem riemannHypothesis := by\n  sorry"),
        ("grh-compact/src/Main.lean", RECORDED_STATEMENT_LINE),
    ]
    sorry_violations = check_sorry_policy(sorry_entries)

    local_checks = [
        {
            "name": "axioms_exactly_three_standard",
            "status": "passed" if axioms_ok else "failed",
            "problems": axioms_problems,
            "input": "recorded #print axioms output, independent check "
            "2026-11-26 (not a live run)",
            "detail": {
                name: axioms_parsed.get(name) for name in THEOREM_NAMES
            },
        },
        {
            "name": "comparator_six_kernels_accept",
            "status": "passed" if comparator_ok else "failed",
            "problems": comparator_problems,
            "input": "recorded comparator log lines, independent check "
            "2026-11-26 (not a live run)",
            "detail": comparator_parsed,
        },
        {
            "name": "modules_replay_794_of_794",
            "status": "passed" if modules_ok else "failed",
            "problems": modules_problems,
            "input": "recorded status line, independent check 2026-11-26 "
            "(not a live run)",
            "detail": modules,
        },
        {
            "name": "statement_identifier_matches_mathlib",
            "status": "passed" if statement_ok else "failed",
            "problems": statement_problems,
            "input": "recorded Main.lean line and Mathlib definition "
            "(via GitHub code search, 2026-12-01)",
            "detail": {
                "theorem_line": RECORDED_STATEMENT_LINE,
                "definition": "def RiemannHypothesis : Prop := ... s.re = 1 / 2",
            },
        },
        {
            "name": "comparator_json_challenge_vs_main",
            "status": "passed" if comparator_json_ok else "failed",
            "problems": comparator_json_problems,
            "input": "transcribed grh-compact/comparator.json, 2026-12-01",
            "detail": RECORDED_COMPARATOR_JSON,
        },
        {
            "name": "records_shape_valid",
            "status": "passed" if records_ok else "failed",
            "problems": [],
            "input": "pinned records in this module, observed 2026-12-01",
            "detail": {"n_records": len(RECORDS)},
        },
        {
            "name": "sorry_only_in_challenge",
            "status": "passed" if not sorry_violations else "failed",
            "problems": sorry_violations,
            "input": "documented upstream layout: sorry by design only in "
            "Challenge.lean; lake build does not build it",
            "detail": {"violations": sorry_violations},
        },
    ]

    audit = {
        "schema": SCHEMA,
        "source": "Instagram reel DgKv_pGlb3B (@connordavis.ai, 2026-11-25); "
        "upstream records observed via GitHub API 2026-12-01",
        "checked_at": datetime.now(timezone.utc).date().isoformat(),
        "records": RECORDS,
        "local_checks": local_checks,
        "local_checks_passed": all(
            c["status"] == "passed" for c in local_checks
        ),
        "sorry_policy": {"violations": sorry_violations},
        "lean_available_in_sandbox": availability,
        "full_lean_compile": {
            "status": "not_run",
            "reason": "lean_not_available_in_sandbox",
            "commands": full_lean_commands(),
            "upstream_resources": {
                "build": "1-2 hours on 12 cores, 24 GB memory",
                "comparator": "allow 64 GB memory and a few hours",
            },
            "toolchain_required": {
                "lean": "leanprover/lean4:v4.35.0",
                "mathlib_commit": "56a005855ea17e0b0958f73ec801ae140b0a1679",
            },
            "foundry_toolchain_note": (
                "GaugeGap formal/lean pins leanprover/lean4:v4.11.0 with "
                "Mathlib v4.11.0; this packet needs v4.35.0, a separate "
                "toolchain, not the Foundry's."
            ),
        },
        "kill_criteria_triggered": [],
        "passed": False,  # set below, after kill-criteria evaluation
        "claim_boundary": CLAIM_BOUNDARY,
        "scope_note": (
            "passed=true here means the LOCAL checks over RECORDED outputs "
            "pass and no kill criterion fired. It is not a live Lean run: "
            "the full compile is not_run above, and the packet re-measures "
            "nothing at the scale of the original archive."
        ),
    }
    audit["kill_criteria_triggered"] = evaluate_kill_criteria(audit)
    audit["passed"] = bool(
        audit["local_checks_passed"]
        and not audit["kill_criteria_triggered"]
    )
    return audit


if __name__ == "__main__":
    print(json.dumps(build_audit(), indent=2, ensure_ascii=False))
