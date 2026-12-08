"""Tests for the Riemann verification packet (riemann-0001).

Two kinds of test here. Most test the checker itself: its parsers accept
the recorded independent-check outputs and reject tampered variants.
The last test scans the packet's own scanned files (hypothesis YAML,
claimcheck doc, evidence JSON) with the Foundry's own claim-boundary
risk patterns (scripts/claim_boundary_audit.py) and requires zero
matches -- the packet must not trip the repo's hard gate.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from gaugegap.riemann_check import (  # noqa: E402
    CLAIM_BOUNDARY,
    KERNEL_ACCEPT_LINES,
    RECORDED_AXIOMS_OUTPUT,
    RECORDED_COMPARATOR_JSON,
    RECORDED_COMPARATOR_LINES,
    RECORDED_DEFINITION,
    RECORDED_MODULES_LINE,
    RECORDED_STATEMENT_LINE,
    RECORDS,
    STANDARD_AXIOMS,
    THEOREM_NAMES,
    THEOREM_TYPES,
    build_audit,
    check_sorry_policy,
    full_lean_commands,
    lean_availability,
    parse_comparator_log,
    parse_modules_line,
    parse_print_axioms_output,
    validate_axioms,
    validate_comparator,
    validate_comparator_json,
    validate_modules,
    validate_record,
    validate_statement_excerpt,
)

# Risk patterns copied from the Foundry's scripts/claim_boundary_audit.py.
RISK_PATTERNS = [
    ("millennium_solution", r"\b(solved|solution to|proof of)\s+(a\s+|the\s+)?(millennium|yang[- ]mills|navier[- ]stokes|riemann)\b"),
    ("named_problem_proof", r"\b((yang[- ]mills|navier[- ]stokes|riemann)\s+.*proof|proof\s+.*(yang[- ]mills|navier[- ]stokes|riemann))\b"),
    ("prize_claim", r"\b(clay prize|million[- ]dollar prize|\$1m|\$1 million)\b"),
    ("proof_complete", r"\b(proof complete|complete proof|fully proven|rigorous proof complete)\b"),
    ("publication_ready", r"\b(ready for publication|publication ready|publishable proof)\b"),
    ("certainty_overclaim", r"\b(proven|proved|guaranteed|cannot fail|definitive)\b"),
    ("ai_discovery_claim", r"\b(ai (discovered|proved|solved))\b"),
    ("quantum_proof_claim", r"\bquantum computer proves\b"),
]


def test_standard_axioms_constant():
    assert tuple(STANDARD_AXIOMS) == (
        "propext",
        "Classical.choice",
        "Quot.sound",
    )


def test_theorem_names_and_types():
    assert len(THEOREM_NAMES) == 5
    assert THEOREM_NAMES[0] == "riemannHypothesis"
    assert THEOREM_TYPES["riemannHypothesis"] == "RiemannHypothesis"
    assert THEOREM_TYPES["riemannZeta_eq_zero_re"] == "RiemannZetaZerosOnLine"
    assert (
        THEOREM_TYPES["LFunction_ne_zero_of_half_lt_re"]
        == "DirichletLNonvanishingRightOfHalf"
    )
    assert THEOREM_TYPES["LFunction_eq_zero_re"] == "DirichletLZerosOnLine"
    assert (
        THEOREM_TYPES["LFunction_eq_zero_re_of_isPrimitive"]
        == "PrimitiveDirichletLZerosOnLine"
    )


def test_parse_axioms_accepts_recorded_output():
    parsed = parse_print_axioms_output(RECORDED_AXIOMS_OUTPUT)
    assert set(parsed) == set(THEOREM_NAMES)
    ok, problems = validate_axioms(parsed)
    assert ok is True
    assert problems == []
    for name in THEOREM_NAMES:
        assert sorted(parsed[name]) == sorted(STANDARD_AXIOMS)


def test_parse_axioms_rejects_extra_axiom():
    tampered = RECORDED_AXIOMS_OUTPUT.replace(
        "'riemannHypothesis' depends on axioms: "
        "[propext, Classical.choice, Quot.sound]",
        "'riemannHypothesis' depends on axioms: "
        "[propext, Classical.choice, Quot.sound, sorryAx]",
    )
    parsed = parse_print_axioms_output(tampered)
    ok, problems = validate_axioms(parsed)
    assert ok is False
    assert any("riemannHypothesis" in p for p in problems)


def test_parse_axioms_rejects_missing_theorem():
    lines = RECORDED_AXIOMS_OUTPUT.splitlines()[:4]
    parsed = parse_print_axioms_output("\n".join(lines))
    ok, problems = validate_axioms(parsed)
    assert ok is False
    assert any("LFunction_eq_zero_re_of_isPrimitive" in p for p in problems)


def test_parse_axioms_rejects_malformed_line():
    bad = RECORDED_AXIOMS_OUTPUT + "\nriemannHypothesis depends on stuff\n"
    try:
        parse_print_axioms_output(bad)
    except ValueError as exc:
        assert "unparseable axioms line" in str(exc)
    else:
        raise AssertionError("malformed axioms line did not raise")


def test_parse_comparator_accepts_recorded_log():
    parsed = parse_comparator_log(RECORDED_COMPARATOR_LINES)
    assert len(parsed) == 6
    assert set(parsed) == set(KERNEL_ACCEPT_LINES)
    ok, problems = validate_comparator(parsed)
    assert ok is True
    assert problems == []
    assert all(parsed.values())


def test_parse_comparator_rejects_missing_kernel():
    tampered = RECORDED_COMPARATOR_LINES.replace(
        "con-ron kernel accepts the solution", "con-ron kernel timed out"
    )
    parsed = parse_comparator_log(tampered)
    assert parsed["con-ron"] is False
    ok, problems = validate_comparator(parsed)
    assert ok is False
    assert any("con-ron" in p for p in problems)


def test_parse_modules_line():
    counts = parse_modules_line(RECORDED_MODULES_LINE)
    assert counts == {
        "modules_total": 794,
        "built": 795,
        "replay_ok": 794,
        "replay_bad": 0,
    }
    ok, problems = validate_modules(counts)
    assert ok is True
    assert problems == []


def test_modules_validation_rejects_bad_replay():
    counts = parse_modules_line(
        "modules_total=794 built=795 replay_ok=793 replay_bad=1"
    )
    ok, problems = validate_modules(counts)
    assert ok is False
    assert any("replay_bad=1" in p for p in problems)


def test_statement_excerpt_valid_and_tampered():
    text = RECORDED_STATEMENT_LINE + "\n" + RECORDED_DEFINITION
    ok, problems = validate_statement_excerpt(text)
    assert ok is True
    assert problems == []
    tampered = text.replace(
        "theorem riemannHypothesis : RiemannHypothesis",
        "theorem riemannHypothesis : SomethingElse",
    )
    ok, problems = validate_statement_excerpt(tampered)
    assert ok is False
    assert problems


def test_comparator_json_valid_and_tampered():
    ok, problems = validate_comparator_json(RECORDED_COMPARATOR_JSON)
    assert ok is True
    assert problems == []
    assert RECORDED_COMPARATOR_JSON["challenge_module"] == "Challenge"
    assert RECORDED_COMPARATOR_JSON["solution_module"] == "Main"
    bad = dict(RECORDED_COMPARATOR_JSON, solution_module="Challenge")
    ok, problems = validate_comparator_json(bad)
    assert ok is False
    bad_names = dict(
        RECORDED_COMPARATOR_JSON, theorem_names=["riemannHypothesis"]
    )
    ok, problems = validate_comparator_json(bad_names)
    assert ok is False


def test_record_validation_good_and_bad():
    for record in RECORDS:
        ok, problems = validate_record(record)
        assert ok is True, f"{record.get('kind')}: {problems}"
    compact = next(r for r in RECORDS if r["kind"] == "compact_rewrite")
    assert compact["head_commit"] == "72fead102f663d5c7a407964a13dc0cf9d977207"
    assert compact["lean_toolchain"] == "leanprover/lean4:v4.35.0"
    assert compact["mathlib_commit"] == (
        "56a005855ea17e0b0958f73ec801ae140b0a1679"
    )
    bad_sha = dict(compact, head_commit="not-a-sha")
    ok, _ = validate_record(bad_sha)
    assert ok is False
    bad_url = dict(compact, url="http://github.com/lsernau/grh-lean")
    ok, _ = validate_record(bad_url)
    assert ok is False
    bad_axioms = dict(compact, axioms=["propext", "Classical.choice"])
    ok, _ = validate_record(bad_axioms)
    assert ok is False


def test_sorry_policy():
    # sorry in Challenge.lean is by design and is allowed.
    assert check_sorry_policy([("Challenge.lean", "theorem x := by\n  sorry")]) == []
    # sorry anywhere else is a violation.
    assert check_sorry_policy(
        [("src/Main.lean", "theorem x := by\n  sorry")]
    ) == ["src/Main.lean"]
    # clean files pass.
    assert check_sorry_policy(
        [("src/Main.lean", RECORDED_STATEMENT_LINE)]
    ) == []


def test_lean_absent_and_compile_not_run():
    availability = lean_availability()
    assert set(availability) == {"lean", "lake", "elan", "any"}
    # This sandbox has no Lean toolchain; the audit must say so.
    assert availability["any"] is False
    audit = build_audit()
    assert audit["full_lean_compile"]["status"] == "not_run"
    assert audit["full_lean_compile"]["reason"] == "lean_not_available_in_sandbox"
    assert audit["lean_available_in_sandbox"]["any"] is False


def test_full_lean_commands_target_compact():
    commands = full_lean_commands()
    joined = "\n".join(commands)
    assert "github.com/lsernau/grh-lean" in joined
    assert "grh-compact" in joined
    assert "lake exe cache get" in joined
    assert "lake build" in joined
    assert "lake env lean scripts/PrintAxioms.lean" in joined
    assert "lake comparator --paranoid" in joined
    audit = build_audit()
    assert (
        audit["full_lean_compile"]["toolchain_required"]["lean"]
        == "leanprover/lean4:v4.35.0"
    )
    assert (
        audit["full_lean_compile"]["toolchain_required"]["mathlib_commit"]
        == "56a005855ea17e0b0958f73ec801ae140b0a1679"
    )


def test_kill_criteria_none_triggered():
    audit = build_audit()
    assert audit["kill_criteria_triggered"] == []


def test_audit_passes_local_checks_with_boundary():
    audit = build_audit()
    assert audit["schema"] == "gaugegap.riemann_check_audit.v1"
    assert audit["passed"] is True
    assert audit["local_checks_passed"] is True
    assert len(audit["local_checks"]) == 7
    assert all(c["status"] == "passed" for c in audit["local_checks"])
    assert audit["full_lean_compile"]["status"] == "not_run"
    assert "does not claim" in audit["claim_boundary"]
    assert CLAIM_BOUNDARY in audit["claim_boundary"] or audit["claim_boundary"] == CLAIM_BOUNDARY


def test_evidence_file_matches_audit():
    evidence_path = ROOT / "evidence" / "riemann-0001.audit.json"
    assert evidence_path.exists(), "evidence file not generated yet"
    evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
    audit = build_audit()
    assert evidence["schema"] == audit["schema"]
    assert evidence["passed"] is True
    assert evidence["full_lean_compile"]["status"] == "not_run"
    assert evidence["records"][1]["head_commit"] == (
        "72fead102f663d5c7a407964a13dc0cf9d977207"
    )
    assert evidence["kill_criteria_triggered"] == []


def test_packet_files_pass_claim_boundary_scan():
    """Zero matches for the Foundry's own risk patterns, in every file
    the claim-boundary audit scans. A match here would fail CI's hard
    gate, so the packet is written to have none at all."""
    scanned = [
        ROOT / "hypotheses" / "riemann-0001.yaml",
        ROOT / "docs" / "riemann-claimcheck.md",
        ROOT / "evidence" / "riemann-0001.audit.json",
    ]
    for path in scanned:
        assert path.exists(), f"missing packet file: {path}"
        text = path.read_text(encoding="utf-8")
        for kind, pattern in RISK_PATTERNS:
            for m in re.finditer(pattern, text, flags=re.I):
                line_no = text[: m.start()].count("\n") + 1
                line = text.splitlines()[line_no - 1]
                raise AssertionError(
                    f"{path.name}:{line_no} [{kind}] {line.strip()!r}"
                )
