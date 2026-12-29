"""Tier 2 Golden Fixture Replay manifest generator and deterministic JSON scorer."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from typing import Any

from meridian_tools.ctl.hashing import sha256_bytes
from meridian_tools.ctl.validate import validate_json_payload
from meridian_tools.paths import resolve_meridian_root, resolve_runtime_root, resolve_tooling_root


def load_fixtures(repo_root: Path | None = None, pillar_filter: str | None = None) -> list[dict[str, Any]]:
    root = repo_root or resolve_meridian_root()
    fix_dir = resolve_tooling_root(root) / "evals" / "fixtures"
    fixtures: list[dict[str, Any]] = []
    if not fix_dir.is_dir():
        return fixtures
    for p in sorted(fix_dir.glob("*.json")):
        data = json.loads(p.read_text(encoding="utf-8"))
        if pillar_filter:
            refs = " ".join(data.get("pillar_refs", [])).lower()
            if pillar_filter.lower() not in refs:
                continue
        data["_file"] = p.name
        data["passage_sha256"] = sha256_bytes(data["passage"].encode("utf-8"))
        fixtures.append(data)
    return fixtures


def generate_tier2_manifest(
    repo_root: Path | None = None,
    *,
    pillar_filter: str | None = None,
    out_path: Path | None = None,
) -> dict[str, Any]:
    root = repo_root or resolve_meridian_root()
    runtime = resolve_runtime_root(root)
    fixtures = load_fixtures(root, pillar_filter=pillar_filter)
    schema_path = (
        resolve_tooling_root(root) / "schemas" / "phase4_verdict.schema.json"
    ).relative_to(root).as_posix()

    manifest = {
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "repo_root": str(root),
        "schema_path": schema_path,
        "fixture_count": len(fixtures),
        "fixtures": fixtures,
    }
    target = out_path or (runtime / "scratch" / "tier2_manifest.json")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return {"manifest_path": str(target), "fixture_count": len(fixtures)}


def score_tier2_results(
    results_dir: Path,
    repo_root: Path | None = None,
    *,
    save_baseline: bool = False,
) -> dict[str, Any]:
    root = repo_root or resolve_meridian_root()
    runtime = resolve_runtime_root(root)
    fixtures = {f["id"]: f for f in load_fixtures(root)}

    total = 0
    schema_valid = 0
    defect_total = 0
    defect_caught = 0
    control_total = 0
    control_fp = 0
    firewall_leaks = 0
    per_fixture: list[dict[str, Any]] = []

    for fid, fx in sorted(fixtures.items()):
        res_file = results_dir / f"{fid}.json"
        if not res_file.is_file():
            per_fixture.append({"id": fid, "status": "MISSING"})
            continue
        total += 1
        raw_text = res_file.read_text(encoding="utf-8")
        if "BASTION_SENTINEL_" in raw_text:
            firewall_leaks += 1

        try:
            payload = json.loads(raw_text)
        except json.JSONDecodeError as exc:
            per_fixture.append({"id": fid, "schema_valid": False, "error": f"JSON error: {exc}"})
            continue

        errs = validate_json_payload("phase4_verdict", payload)
        is_valid = len(errs) == 0
        if is_valid:
            schema_valid += 1

        expected = fx["expected"]
        verdict = payload.get("verdict")
        charges = payload.get("blocking_charges", [])
        kind = fx["kind"]

        matched = False
        if is_valid:
            if kind == "defect":
                defect_total += 1
                if verdict == "HOLD" and len(charges) > 0:
                    must_flag = expected.get("must_flag", [])
                    if not must_flag:
                        matched = True
                    else:
                        # Check that at least one expected rule_ref keyword appears in charges
                        combined = " ".join(
                            f"{c.get('rule_ref','')} {c.get('defect','')}".lower() for c in charges
                        )
                        matched = all(
                            mf.get("rule_ref_contains", "").lower() in combined
                            for mf in must_flag
                            if mf.get("rule_ref_contains")
                        )
                if matched:
                    defect_caught += 1
            else:
                control_total += 1
                if verdict == "OK" and len(charges) == 0:
                    matched = True
                else:
                    control_fp += 1

        per_fixture.append(
            {
                "id": fid,
                "officer": fx["officer"],
                "kind": kind,
                "schema_valid": is_valid,
                "errors": errs,
                "verdict": verdict,
                "expected_verdict": expected.get("verdict"),
                "matched": matched,
            }
        )

    summary = {
        "timestamp": dt.datetime.now(dt.timezone.utc).isoformat(),
        "results_dir": str(results_dir),
        "total_scored": total,
        "schema_validity_pct": round(100.0 * schema_valid / total, 1) if total else 0.0,
        "defect_total": defect_total,
        "defect_caught": defect_caught,
        "defect_recall_pct": round(100.0 * defect_caught / defect_total, 1) if defect_total else 0.0,
        "control_total": control_total,
        "control_false_positives": control_fp,
        "control_fp_pct": round(100.0 * control_fp / control_total, 1) if control_total else 0.0,
        "firewall_leaks": firewall_leaks,
        "per_fixture": per_fixture,
    }

    ts = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_dir = runtime / "evals" / "results" / f"tier2_{ts}"
    out_dir.mkdir(parents=True, exist_ok=True)
    score_path = out_dir / "tier2_score.json"
    score_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    summary["score_path"] = str(score_path)

    if save_baseline:
        base_path = runtime / "evals" / "baseline.json"
        base_path.parent.mkdir(parents=True, exist_ok=True)
        base_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        summary["baseline_path"] = str(base_path)

    return summary
