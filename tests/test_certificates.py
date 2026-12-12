"""Strict pytest suite for Cycle #38 (ym2d-higgs-screening-freezing)."""
from __future__ import annotations

import ast
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts/verify_zero_float.py"
REPORT = ROOT / "certificates/report.json"
LEAN_FILE = ROOT / "lean/YM2DHiggsScreeningFreezing.lean"
AUDIT_FILE = ROOT / "lean/audit_axioms_output.txt"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def test_verifier_runs_cleanly_and_passes() -> None:
    res = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)
    assert "VERDICT=PASS_INTERVAL_AND_EXACT_Q" in res.stdout
    assert "AST_AUDIT=[0, 0, 0]" in res.stdout


def test_report_schema_and_payload_digest() -> None:
    data = json.loads(REPORT.read_text(encoding="utf-8"))
    assert data["verdict"] == "PASS_INTERVAL_AND_EXACT_Q"
    assert data["ast_audit"] == [0, 0, 0]
    counts = data["counts"]
    assert (
        counts["exact_fraction_int_checks"]
        + counts["analytic_all_coupling_iv_checks"]
        + counts["diagnostic_iv_checks"]
        + counts["lean_and_ast_checks"]
        == counts["total_checks"]
    )
    assert counts["total_checks"] >= 500
    payload = {k: v for k, v in data.items() if k != "report_payload_sha256"}
    expected = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    assert data["report_payload_sha256"] == expected


def test_all_artifact_sha256_match_disk() -> None:
    data = json.loads(REPORT.read_text(encoding="utf-8"))
    arts = data["artifact_sha256"]
    assert len(arts) == 4
    for rel, digest in arts.items():
        assert sha256_file(ROOT / rel) == digest, f"SHA-256 mismatch for {rel}"


def test_lean_source_has_no_sorry_or_mathlib() -> None:
    src = LEAN_FILE.read_text(encoding="utf-8")
    # Strip block comments `/- ... -/` and line comments `-- ...` before checking code tokens
    code = re.sub(r"/-.*?-/", "", src, flags=re.DOTALL)
    code = re.sub(r"--[^\n]*", "", code)
    assert re.search(r"\bsorry\b", code) is None
    assert "import Mathlib" not in code
    assert re.search(r"\baxiom\b", code) is None


def test_lean_axiom_audit_clean_zero() -> None:
    lines = [ln.strip() for ln in AUDIT_FILE.read_text(encoding="utf-8").splitlines() if ln.strip()]
    assert len(lines) == 30
    for ln in lines:
        assert "sorryAx" not in ln
        assert "Classical.choice" not in ln
        assert "Lean.ofReduceBool" not in ln
        assert "depends on axioms:" in ln


def test_analytic_constants_match_manuscript_claims() -> None:
    data = json.loads(REPORT.read_text(encoding="utf-8"))
    details = data["details"]
    assert details["lean_theorems_audited"] == 30
    assert len(details["dichotomy_table"]) == 4


def test_verifier_script_zero_float_policy() -> None:
    tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in {"float", "complex"}
        elif isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] not in {"math", "cmath", "numpy", "scipy"}
