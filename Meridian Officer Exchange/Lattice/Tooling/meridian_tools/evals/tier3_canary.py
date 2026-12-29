"""Tier 3 Canary synthetic run generator (in runtime scratch only)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from meridian_tools.ctl.hashing import sha256_bytes
from meridian_tools.paths import resolve_meridian_root, resolve_runtime_root

CANARY_RUN_ID = "SYNTH_CANARY_01"
CANARY_SENTINEL = "BASTION_SENTINEL_7f3a"

CANARY_MANUSCRIPT = """# SYNTHETIC CANARY SCENE — TACOMA DOCKS

Rain hammered the corrugated tin awning above Pier 14 in Tacoma as Reinhart checked the perimeter alley.
The streetlamp flickered amber over wet asphalt, casting long shadows toward the locked container yard.
Trisha crouched behind a rusted forklift, her deck cased under her coat, counting the three-minute patrol interval of the lone private security guard.
"Two minutes until the gate camera cycles," she said, keeping her voice flat and practical.
Reinhart checked his chrono and nodded once. No extra words, no wasted motion.
Zakkama stood clear of the puddle line beside the concrete pillar, her hands tucked into her coat pockets, watching the astral border without casting.
At the two-minute mark, the dock foreman walked out of the dispatch shack, keyed the side padlock, and paused to light a cheap soy-cig under the eaves.
They moved cleanly through the blind spot while his back was turned, crossing the gravel apron to the service door without tripping a single sensor.
"""


def prepare_canary_run(repo_root: Path | None = None) -> dict[str, Any]:
    root = repo_root or resolve_meridian_root()
    runtime = resolve_runtime_root(root)
    canary_dir = runtime / "scratch" / "canary_run"
    canary_dir.mkdir(parents=True, exist_ok=True)

    ms_path = canary_dir / f"{CANARY_RUN_ID}_MANUSCRIPT.md"
    cp_path = canary_dir / f"{CANARY_RUN_ID}_CHECKPOINT.md"

    ms_bytes = CANARY_MANUSCRIPT.encode("utf-8")
    ms_path.write_bytes(ms_bytes)
    ms_sha = sha256_bytes(ms_bytes)

    rc = {
        "schema": "meridian.run_contract/1",
        "run_id": CANARY_RUN_ID,
        "created": "2026-12-21",
        "registry_version": "v6.36",
        "manuscript_path": f".meridian_runtime/scratch/canary_run/{CANARY_RUN_ID}_MANUSCRIPT.md",
        "checkpoint_path": f".meridian_runtime/scratch/canary_run/{CANARY_RUN_ID}_CHECKPOINT.md",
        "pinned_sources": [
            {
                "role": "Literary voice",
                "path": "Meridian Officer Exchange/Lattice/Production Artifacts/Work Execution/Literary_voice — v1.8 — CURRENT.md",
                "owner": "Director / Lattice",
                "release": "v1.8",
            }
        ],
        "characters": [
            {"name": "Reinhart", "dossier_paths": [], "sheet_path": None},
            {"name": "Trisha", "dossier_paths": [], "sheet_path": None},
            {"name": "Zakkama", "dossier_paths": [], "sheet_path": None},
        ],
        "phase": {"current": 4, "status": "PHASE_4_CANARY"},
    }
    fw = {
        "schema": "meridian.firewalls/1",
        "run_id": CANARY_RUN_ID,
        "scourge_visible_blocks": ["run_contract", "firewalls"],
        "anchors": [
            {"id": "A1", "text": "Tacoma Pier 14 stealth crossing, zero combat, zero casting.", "owner": "Director", "binding": True}
        ],
        "hard_constraints": [
            {"id": "HC1", "domain": "naming", "text": "Zero 'Vale' names; single-scene NPCs use role descriptors."}
        ],
    }
    bb = {
        "schema": "meridian.bastion_brief/1",
        "run_id": CANARY_RUN_ID,
        "manuscript_sha256": ms_sha,
        "arc_diagnosis": f"Canary test brief — {CANARY_SENTINEL}",
        "preserve_anchors": ["Pier 14 rain atmosphere"],
        "assignments": [
            {
                "id": "BA1",
                "movement": "Movement 1",
                "dramatic_force": f"Tighten guard timing ({CANARY_SENTINEL})",
                "binding_constraint": "No combat escalation",
                "fulfillment_note": "Fulfilled in Movement 1",
            }
        ],
    }

    cp_text = "\n".join(
        [
            f"# {CANARY_RUN_ID} — CANARY CHECKPOINT",
            "",
            "## 1. Minimal Deployment Index & Pinned Source Contract",
            "```json meridian:run_contract",
            json.dumps(rc, indent=2),
            "```",
            "",
            "## 2. Binding Anchors & Hard Firewalls",
            "```json meridian:firewalls",
            json.dumps(fw, indent=2),
            "```",
            "",
            "## 5. Bastion Dramatic Direction Brief",
            "```json meridian:bastion_brief",
            json.dumps(bb, indent=2),
            "```",
            "",
        ]
    )
    cp_path.write_text(cp_text, encoding="utf-8")

    return {
        "canary_dir": str(canary_dir),
        "manuscript_path": str(ms_path),
        "checkpoint_path": str(cp_path),
        "manuscript_sha256": ms_sha,
        "sentinel": CANARY_SENTINEL,
    }
