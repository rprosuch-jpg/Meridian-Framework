"""Consumer profile allowlists and firewall enforcement."""

from __future__ import annotations

from typing import Any


class FirewallError(PermissionError):
    """Raised when a consumer profile requests a disallowed control block."""


PROFILE_ALLOWLISTS: dict[str, frozenset[str]] = {
    "scourge": frozenset({"run_contract", "firewalls"}),
    "bastion": frozenset({"run_contract", "firewalls"}),
    "forge_p4": frozenset({"run_contract", "firewalls"}),
    "atlas_p4": frozenset({"run_contract", "firewalls"}),
    "rufus_p4": frozenset({"run_contract", "firewalls"}),
    "phase5_promoter": frozenset({"run_contract", "phase4_verdicts"}),
    "archibald_closure": frozenset({"run_contract", "phase4_verdicts", "phase5_receipt"}),
}


def check_profile_access(profile: str, requested_blocks: list[str]) -> None:
    if profile not in PROFILE_ALLOWLISTS:
        raise ValueError(
            f"Unknown consumer profile '{profile}'. Valid: {sorted(PROFILE_ALLOWLISTS)}"
        )
    allowed = PROFILE_ALLOWLISTS[profile]
    denied = [b for b in requested_blocks if b not in allowed]
    if denied:
        raise FirewallError(
            f"FIREWALL: profile '{profile}' is denied block(s) {denied} "
            f"(allowed: {sorted(allowed)})"
        )


def _ranges_overlap(a_list: list[Any], b_list: list[Any]) -> bool:
    for a in a_list:
        if not isinstance(a, dict):
            continue
        a_s, a_e = a.get("start"), a.get("end")
        if not isinstance(a_s, int) or not isinstance(a_e, int):
            continue
        for b in b_list:
            if not isinstance(b, dict):
                continue
            b_s, b_e = b.get("start"), b.get("end")
            if not isinstance(b_s, int) or not isinstance(b_e, int):
                continue
            if a_s <= b_e and b_s <= a_e:
                return True
    return False


def _detect_coupled_conflicts(latest_verdicts: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Detect Phase 4 conflict_flag=true deltas and any coupled sibling-officer deltas."""
    conflicted: list[dict[str, Any]] = []
    for v in latest_verdicts:
        spec = v.get("specialist")
        for d in v.get("candidate_deltas", []):
            if isinstance(d, dict) and d.get("conflict_flag") is True:
                conflicted.append(
                    {
                        "specialist": spec,
                        "character": d.get("character"),
                        "delta_type": d.get("delta_type"),
                        "target_path": d.get("target_path"),
                        "source_lines": d.get("source_lines", []),
                        "escalation_reason": d.get("escalation_reason"),
                    }
                )
    if not conflicted:
        return None

    coupled_siblings: list[dict[str, Any]] = []
    for v in latest_verdicts:
        spec = v.get("specialist")
        for d in v.get("candidate_deltas", []):
            if not isinstance(d, dict) or d.get("unchanged_state") is True or d.get("conflict_flag") is True:
                continue
            d_char = str(d.get("character") or "").strip().lower()
            d_lines = d.get("source_lines") or []
            coupled_by: list[dict[str, Any]] = []
            for c in conflicted:
                if c["specialist"] == spec:
                    continue
                reasons: list[str] = []
                if d_char and d_char == str(c.get("character") or "").strip().lower():
                    reasons.append("character")
                if _ranges_overlap(d_lines, c.get("source_lines") or []):
                    reasons.append("source_lines")
                if reasons:
                    coupled_by.append(
                        {
                            "conflict_specialist": c["specialist"],
                            "conflict_character": c["character"],
                            "via": reasons,
                        }
                    )
            if coupled_by:
                coupled_siblings.append(
                    {
                        "specialist": spec,
                        "character": d.get("character"),
                        "delta_type": d.get("delta_type"),
                        "target_path": d.get("target_path"),
                        "source_lines": d_lines,
                        "coupled_with": coupled_by,
                    }
                )

    return {
        "conflicted_deltas": conflicted,
        "coupled_sibling_deltas": coupled_siblings,
    }


def shape_for_profile(
    profile: str,
    blocks: dict[str, Any],
    *,
    officer: str | None = None,
) -> dict[str, Any]:
    """Apply consumer-specific projection (e.g., Phase 5 delta filtering, Archibald summary)."""
    out = dict(blocks)
    if profile == "phase5_promoter" and "phase4_verdicts" in out:
        verdicts = out["phase4_verdicts"]
        if isinstance(verdicts, list) and verdicts:
            dict_verdicts = [v for v in verdicts if isinstance(v, dict)]
            max_round_by_spec: dict[Any, int] = {}
            for v in dict_verdicts:
                spec = v.get("specialist")
                rnd = v.get("round", 1)
                if spec not in max_round_by_spec or rnd > max_round_by_spec[spec]:
                    max_round_by_spec[spec] = rnd
            all_latest = [
                v
                for v in dict_verdicts
                if v.get("round", 1) == max_round_by_spec[v.get("specialist")]
            ]
            coupled = _detect_coupled_conflicts(all_latest)
            if coupled is not None:
                out["coupled_conflicts"] = coupled
            selected = (
                [v for v in all_latest if v.get("specialist") == officer]
                if officer
                else all_latest
            )
            out["phase4_verdicts"] = [
                {
                    "specialist": v.get("specialist"),
                    "round": v.get("round"),
                    "manuscript_sha256": v.get("manuscript_sha256"),
                    "verdict": v.get("verdict"),
                    "verdict_code": v.get("verdict_code"),
                    "candidate_deltas": v.get("candidate_deltas", []),
                }
                for v in selected
            ]
    elif profile == "archibald_closure" and "phase4_verdicts" in out:
        verdicts = out["phase4_verdicts"]
        if isinstance(verdicts, list):
            out["phase4_verdicts"] = [
                {
                    "round": v.get("round"),
                    "specialist": v.get("specialist"),
                    "manuscript_sha256": v.get("manuscript_sha256"),
                    "verdict": v.get("verdict"),
                    "verdict_code": v.get("verdict_code"),
                }
                for v in verdicts
                if isinstance(v, dict)
            ]
    return out
