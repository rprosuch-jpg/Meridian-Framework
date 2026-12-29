"""Read-only parser for the sole CURRENT Canonical Registry markdown file."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

_INVENTORY_LINE_RE = re.compile(
    r"^\s*-\s+([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*`([^`]+)`\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*$"
)
_VERSION_RE = re.compile(r"Canonical Registry\s+(v\d+\.\d+)\s+—\s+CURRENT\.md$")


@dataclass(frozen=True)
class RegistryEntry:
    source_role: str
    release: str
    workspace_path: str
    owner: str
    classification: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "source_role": self.source_role,
            "release": self.release,
            "workspace_path": self.workspace_path,
            "owner": self.owner,
            "classification": self.classification,
        }


def find_current_registries(repo_root: Path) -> list[Path]:
    gov_dir = repo_root / "Meridian — Governance Sources"
    if not gov_dir.is_dir():
        return []
    return sorted(gov_dir.glob("Canonical Registry*CURRENT.md"))


def parse_registry_file(path: Path) -> tuple[str, list[RegistryEntry]]:
    m = _VERSION_RE.search(path.name)
    version = m.group(1) if m else "UNKNOWN"
    entries: list[RegistryEntry] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        em = _INVENTORY_LINE_RE.match(line)
        if em:
            entries.append(
                RegistryEntry(
                    source_role=em.group(1).strip(),
                    release=em.group(2).strip(),
                    workspace_path=em.group(3).strip(),
                    owner=em.group(4).strip(),
                    classification=em.group(5).strip(),
                )
            )
    return version, entries
