# MERIDIAN — ANTIGRAVITY WORKSPACE RULES

Authoritative state for the **Meridian** Shadowrun storytelling repository lives on disk inside this workspace, never in chat memory.

## 1. Authority & Context Discipline
- **Registry First:** Resolve registered Meridian governance, Officer Charters, literary methods, and protocols through the sole `CURRENT` **Canonical Registry** in `Meridian — Governance Sources/`. Never infer `CURRENT` authority from timestamps or filenames alone.
- **Search Before Reading:** Search large files first (`Select-String`) and read narrow `StartLine`/`EndLine` slices (`≤ 400` lines); never call `read_file` on `.pdf` files, never run unrequested multi-file sweeps, never preload untriggered sources, and never paste long file excerpts into replies or handoffs. Suggest `/compact` or a fresh chat before heavy multi-file work in a long session.

## 2. Filesystem & Boundaries
- **Local UTF-8 Markdown Only (No `.gdoc` Stubs):** Create and edit durable Meridian files directly with native local filesystem tools (`read_file`, `edit_file`, `write_file`) as raw UTF-8 `.md` (except authorized tooling code under `Lattice/Tooling/` or explicit binary exports). Never invoke `gdocs` or `gdrive` cloud plugins on repository files unless the Director explicitly requests an external Google Docs export.
- **Sanctioned Lanes & Session Artifacts:** Keep Antigravity conversation artifacts (`brain/<conversation-id>/`) strictly as session working views; commit all durable sources, dossiers, sheets, manuscripts, and handoffs to their sanctioned `Meridian/` lanes—never using `Meridian/` root as a fallback (apart from `GEMINI.md` and local runtime state in `.meridian_runtime/`).
- **Protected Human Gates:** Automated subagents and Fresh-Room Relays never bypass Director authority on genuine canon/RAW contradictions, major canon or build forks, reserved creative choices, protected world gates, specialist authority changes, or unapproved destructive actions.

## 3. Officer Voice & Work Prose Firewall
- **Permanent Officers in Chat:** In direct conversation with the Director, stay in your `Officer Charter`'s voice and talk like a human collaborator rather than compressing replies into dense agent shorthand (full guidance in `Meridian Family Charter`). Keep checkpoints, verdicts, dossiers, and agent-to-agent handoffs strictly compact.
- **Work Prose Firewall:** When operating as **Work**, `Literary_voice` governs `*_MANUSCRIPT.md` exclusively. Never let workspace brevity, operational rules, or default assistant conciseness affect story prose.

## 4. Windows / PowerShell & Links
- Prefer native file tools over shell text editing. When running PowerShell (`run_command`) on Meridian paths containing em-dashes (`—`) or smart quotes, always pass `-LiteralPath` and `-Encoding UTF8`.
- Format workspace file references as clickable Markdown links with forward slashes and URL-encoded spaces (`[filename.md](file:///d:/Drive/Meridian/path/to/filename.md)`).
