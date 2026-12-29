# Meridian Framework — Multi-Agent Governance & Production Architecture Showcase

> **Non-authoritative snapshot** exported from live `Canonical Registry v6.75 — CURRENT` on `2026-12-29T23:53:48Z`.  
> Creative manuscripts, character dossiers/sheets, personal-assistant files, copyrighted sourcebooks, and local runtime caches are intentionally excluded.

Meridian is a local-first, Markdown-grounded multi-agent architecture designed for long-horizon collaborative fiction production in Antigravity Gemini. It keeps **authority on disk**, isolates context across clean-room phases, enforces adversarial firewalls mechanically, and backs prose workflows with lightweight Python control-plane tooling.

---

## Core Architectural Patterns

### 1. Single-Source-of-Truth Registry
- Every permanent governance document, Officer Charter, method, and protocol is indexed once in [`Canonical Registry v6.75 — CURRENT.md`](<Meridian — Governance Sources/Canonical Registry v6.75 — CURRENT.md>).
- Evergreen skills and navigation maps reference dependencies by **functional role + owner + directory** rather than hardcoding version numbers.
- Supersession follows a strict transaction order: **publish successor -> verify by readback -> archive predecessor intact -> update Canonical Registry LAST**.

### 2. 11 Specialist Officers + Disposable `Work` Rooms
Jurisdiction is split across 11 permanent specialist branches defined in [`Meridian Family Charter v3.14 — CURRENT.md`](<Meridian — Governance Sources/Meridian Family Charter v3.14 — CURRENT.md>)—each initialized via a thin `.agents/skills/<officer>/SKILL.md` entrypoint:

| Role | Officer | Core Domain |
|---|---|---|
| Triage & Routing | **Compass** | Front-door routing for unclear requests |
| Systems & Tooling | **Lattice** | Protocols, skills, subagent transport, schemas, evals, RAG CLI |
| Records Custody | **Archibald** | Registry custody, provenance, duplicate hygiene, cleanup |
| Macro Continuity | **Virgil** | Corpus chronology, long-range setup/payoff, ripple analysis |
| Idea Expansion | **Vesper** | Collaborative brainstorming and optional nonbinding Blueprints |
| Character Canon | **Forge** | Personal character canon and paired dossier architecture |
| Setting Lore | **Atlas** | World lore, location/run design, sourcebook switchboard, `LORE OK` |
| Rules & Mechanics | **Rufus** | RAW adjudication, character sheets/builds, `MECHANICS OK` |
| Visual Continuity | **Clara** | Approved-style portrait workflows and visual continuity |
| Dramatic Direction | **Bastion** | Phase 1 -> Phase 2 Dramatic Direction Gate (`Direction: *`) |
| Adversarial Audit | **Scourge** | Phase 4 cold post-production Literary Adversary (`PROSE OK`) |

**`Work`** (`.agents/skills/work/SKILL.md`) is a disposable execution environment that externalizes state to disk (`*_MANUSCRIPT.md` + `*_CHECKPOINT.md`) so any phase can resume cold from disk.

### 3. Five-Phase Clean-Context Relay
Substantial stories move across five isolated context windows (`1 -> 2 -> 3 -> 4 -> 5`) governed by `Universal Work Execution Protocol` and `Subagent & Handoff Transport Standard`:
1. **Phase 1 — First Draft:** Progressive drafting (`1 Movement = 1 Write Turn`), ending with a clean-context **Bastion** Dramatic Direction Gate.
2. **Phase 2 — Whole-Story Development:** Cold resume executing Bastion's binding direction assignments in `Literary_voice`.
3. **Phase 3 — Five-Pass Refinement:** Dedicated prose polish under `Work — Final Prose Refinement Protocol`.
4. **Phase 4 — Specialist Audit & Repair:** Parallel clean-context `invoke_subagent` fan-out across **Forge**, **Atlas**, **Rufus**, and **Scourge** against the exact manuscript SHA-256, with selective targeted idle-subagent re-verification on modified scene slices.
5. **Phase 5 — Acceptance, Promotion, Closure & Cleanup:** Autonomous promotion of verified non-contradictory deltas and lean **Archibald** closure with a hard terminal stop (or optional finite `Batch queue` handoff to Virgil).

### 4. Adversarial Firewall (Virgil–Scourge–Bastion)
- **Bastion** directs dramatic tension between Phase 1 and Phase 2; **Scourge** prosecutes the finished manuscript cold in Phase 4.
- Scourge receives **only** the governing `run_contract` + `firewalls` slice via `meridian-ctl extract --profile scourge`—`bastion_brief` is mechanically denied (exit code `1` / `FIREWALL`).

### 5. Token-Conservation Patterns
- **Two-turn batched bootstrap:** `Canonical Registry` first, then parallel reads of Charter, Map, and standards.
- **Bounded Subagent Fast-Path:** Registry-verified Phase 4/5 parents pass exact pinned paths so subagents skip Governance/Map preloads.
- **Zero-Delta Skip & Targeted Slice-Edits:** Phase 5 skips unchanged dossiers/sheets completely and reads only `<=120`-line slices around modified targets.
- **On-Demand Heavyweight References:** Large references and `sr5-search` use search-first, bounded-slice reads (zero default preload; zero PDF parsing).

---

## Verified Control-Plane Tooling (`v6.75`)
Source lives in [`Meridian Officer Exchange/Lattice/Tooling/`](<Meridian Officer Exchange/Lattice/Tooling/README.md>) (**69 files**, **8 generated JSON Schemas**, **6 pytest suites**, **16 synthetic Tier 2 fixtures**). Local runtime state (`.meridian_runtime/`) is excluded from this repo.

- **`meridian-ctl`** — Strict Pydantic v2 (`extra="forbid"`) validation and consumer-profile firewall enforcement for fenced `json meridian:<block>` control blocks in `*_CHECKPOINT.md`, plus SHA-256 hashing, schema-bound subagent return checks (max 2 repair retries via `send_message`), and deterministic book-scale `editorial scan` / `editorial compile` utilities.
- **`meridian-evals`** — Tier 1 deterministic lints (`L01–L12`), Tier 2 blind golden fixture replay, and Tier 3 synthetic Phase 4 canary.
  - Verified baseline (`2026-12-21T14:14:00.633078+00:00`): **16 synthetic fixtures** scored | **100.0% schema validity** | **6/8 defects caught (75.0% recall)** | **0/8 control false positives (0.0%)** | **0 firewall leaks**.
- **`sr5-search`** — Local-only hybrid RAG locator (SQLite `FTS5` BM25 + `sqlite-vec` ONNX `BAAI/bge-small-en-v1.5` 384d + RRF `k=10`) strictly over local plain-text extracts. Every hit carries `evidence_label: "UNVERIFIED_LOCATOR"` requiring direct bounded slice verification.

---

## Repository Navigation
- Start with [`llms.txt`](llms.txt) for the recommended curated reading order.
- See [`SHOWCASE_MANIFEST.md`](SHOWCASE_MANIFEST.md) for export timestamp, exclusions, and the complete sorted file inventory.
- Exact workspace-relative paths are preserved so internal cross-references in [`Canonical Registry v6.75 — CURRENT.md`](<Meridian — Governance Sources/Canonical Registry v6.75 — CURRENT.md>) and [`Meridian Officer Exchange — Source Dependency & Handoff Map v8.22 — CURRENT.md`](<Meridian Officer Exchange/Meridian Officer Exchange — Source Dependency & Handoff Map v8.22 — CURRENT.md>) resolve directly.
