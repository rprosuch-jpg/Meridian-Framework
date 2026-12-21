"""Unit tests for Tier 2 manifest/scorer and Tier 3 canary preparation."""

from __future__ import annotations

import json
from pathlib import Path

from geminian_tools.ctl.cli import main as ctl_main
from geminian_tools.ctl.validate import validate_checkpoint_file
from geminian_tools.evals.tier2 import generate_tier2_manifest, load_fixtures, score_tier2_results
from geminian_tools.evals.tier3_canary import CANARY_SENTINEL, prepare_canary_run
from geminian_tools.paths import resolve_geminian_root


def test_sixteen_fixtures_load_cleanly():
    root = resolve_geminian_root()
    fxs = load_fixtures(root)
    assert len(fxs) == 16
    defects = [f for f in fxs if f["kind"] == "defect"]
    controls = [f for f in fxs if f["kind"] == "control"]
    assert len(defects) == 8
    assert len(controls) == 8


def test_tier2_manifest_and_scorer(tmp_path: Path):
    root = resolve_geminian_root()
    m_path = tmp_path / "manifest.json"
    info = generate_tier2_manifest(root, out_path=m_path)
    assert info["fixture_count"] == 16
    assert m_path.is_file()

    # Synthesize perfect verdict files for all 16 fixtures to verify scorer math
    res_dir = tmp_path / "results"
    res_dir.mkdir()
    for fx in load_fixtures(root):
        exp = fx["expected"]
        charges = []
        if exp["verdict"] == "HOLD":
            kw = exp["must_flag"][0]["rule_ref_contains"]
            charges.append(
                {
                    "id": "C1",
                    "severity": "Major",
                    "lines": {"start": 1, "end": 2},
                    "rule_ref": f"Rule: {kw}",
                    "evidence_quote": "snippet",
                    "defect": f"Violates {kw}",
                    "required_fix_constraint": "Fix violation",
                }
            )
        verdict = {
            "schema": "geminian.phase4_verdict/1",
            "run_id": fx["context_blocks"]["run_contract"]["run_id"],
            "round": 1,
            "specialist": fx["officer"],
            "manuscript_path": fx["context_blocks"]["run_contract"]["manuscript_path"],
            "manuscript_sha256": fx["passage_sha256"],
            "verdict": exp["verdict"],
            "verdict_code": exp["verdict_code"],
            "blocking_charges": charges,
            "modified_scenes_checked": [{"start": 1, "end": 3}],
            "candidate_deltas": [],
        }
        (res_dir / f"{fx['id']}.json").write_text(json.dumps(verdict), encoding="utf-8")

    summary = score_tier2_results(res_dir, root, save_baseline=False)
    assert summary["total_scored"] == 16
    assert summary["schema_validity_pct"] == 100.0
    assert summary["defect_recall_pct"] == 100.0
    assert summary["control_fp_pct"] == 0.0
    assert summary["firewall_leaks"] == 0


def test_tier3_canary_prepares_valid_checkpoint_and_firewall(capsys):
    root = resolve_geminian_root()
    info = prepare_canary_run(root)
    cp = Path(info["checkpoint_path"])
    assert cp.is_file()
    val = validate_checkpoint_file(cp, repo_root=root)
    assert val.ok, val.errors

    # Scourge extract must exclude sentinel
    rc = ctl_main(["extract", str(cp), "--profile", "scourge", "--block", "run_contract", "--block", "firewalls"])
    out = capsys.readouterr().out
    assert rc == 0
    assert CANARY_SENTINEL not in out
