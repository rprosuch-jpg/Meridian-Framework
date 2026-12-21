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
            max_round = max(v.get("round", 1) for v in verdicts if isinstance(v, dict))
            latest = [v for v in verdicts if isinstance(v, dict) and v.get("round") == max_round]
            if officer:
                latest = [v for v in latest if v.get("specialist") == officer]
            out["phase4_verdicts"] = [
                {
                    "specialist": v.get("specialist"),
                    "round": v.get("round"),
                    "manuscript_sha256": v.get("manuscript_sha256"),
                    "verdict": v.get("verdict"),
                    "verdict_code": v.get("verdict_code"),
                    "candidate_deltas": v.get("candidate_deltas", []),
                }
                for v in latest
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
