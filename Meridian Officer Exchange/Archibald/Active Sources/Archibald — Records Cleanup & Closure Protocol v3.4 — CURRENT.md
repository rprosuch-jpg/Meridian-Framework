# ARCHIBALD — RECORDS CLEANUP & CLOSURE PROTOCOL
**Revision:** v3.4 | CURRENT | 30 December 2026
**Workspace path:** `Meridian Officer Exchange/Archibald/Active Sources/Archibald — Records Cleanup & Closure Protocol v3.4 — CURRENT.md`
**Owner:** Archibald — Records Officer
**Immediate predecessor:** `Archibald — Records Cleanup & Closure Protocol v3.3 — SUPERSEDED.md` (retained intact in `Archibald — Source Provenance/`).
**Release scope:** Updates §4 (Track 2) to reflect `meridian-evals lint` (`L01–L12`) mechanical checks (thin-skill caps, shared core boot-set budget, and the `46 KB` `L12` threshold) with manual fallback, and adds `§2.7` single-home / scope-bleed drift flagging to §5 and §6.

---

## 1. Purpose & Core Principle
Enforce repository hygiene, curb governing-file bloat, stage disposable files for single-folder human deletion, and execute lean post-production story closure while preserving cold-session reconstructability.

**Core Principle:** Cleanup is working-set reduction and bloat control, not ceremony. A successful pass leaves the next session reading less while knowing everything required to operate.

---

## 2. Deletion Staging — The Recycle Bin Lane
Archibald never executes irreversible file deletion.

- **Staging destination:** `Meridian Officer Exchange/Archive/_RECYCLE_BIN/`
- **Eligible for staging:** Non-Markdown workspace stubs, temporary scratch or recovery residue, un-transferred standalone Scourge case reports, obsolete working copies, and exact duplicates carrying zero unique provenance.
- **Preserved outside staging:** Provenance-bearing superseded authorities move intact to their mapped `Source Provenance/` or `Governance Provenance/` lane under `Meridian — File Mutation & Publication Standard — CURRENT`, never to `_RECYCLE_BIN/`.
- **Human disposal:** The Director reviews and empties `_RECYCLE_BIN/` at will. No separate destructive manifest is required for staging.

---

## 3. Track 1 — Lean Phase 5 Story Closure
Triggered automatically by **Work** in Phase 5 under `Meridian — Subagent & Handoff Transport Standard — CURRENT` (Bounded Subagent Fast-Path).

1. Load only the profile-extracted closure slice (`meridian-ctl extract --profile archibald_closure` or equivalent checkpoint slice), own `Officer Charter`, this Protocol, and `Meridian — File Mutation & Publication Standard — CURRENT`.
2. Inspect the owning production folder for non-Markdown stubs or temporary residue and move any eligible items to `_RECYCLE_BIN/`.
3. Synchronize `Meridian — Characters/Characters — Current Dossier Index — CURRENT.md` via targeted search only when a participating character's dossier or mechanical sheet filename or version changed.
4. Write `json meridian:phase5_receipt` into `*_CHECKPOINT.md`, validate the checkpoint when tooling is available, and close the run as `CLOSED / ACCEPTED & CLEANED`.

---

## 4. Track 2 — Triggerable Repository Hygiene & Bloat Audit
Triggered on demand by the Director for either a named lane or the full repository. Execute in order:

1. **Mechanical Pre-Check First:** Run `meridian-evals lint` (`L01–L12`) before manual file reads to mechanically detect broken `Canonical Registry` paths, competing `CURRENT` siblings, missing lanes, schema/routing drift, thin-skill caps, shared core boot-set budget breaches, and `46 KB` (`46,080`-byte) single-read governance threshold breaches (`L12`).
2. **Active Lane Enforcement:** Verify `Meridian — Governance Sources/` and every officer's `Active Sources/` hold only durable `CURRENT` authorities owned by that lane. Relocate unarchived superseded predecessors to mapped provenance lanes and disposable noise to `_RECYCLE_BIN/`.
3. **Inbox Drainage:** Sweep `Meridian Officer Exchange/Inboxes/` and verify every handoff against live repository state rather than relying on its filename lifecycle status. When a handoff's requested work is verified as implemented or obsolete against current authorities, dispose of it directly—relocating provenance-bearing records to `Archive/` and zero-provenance residue to `_RECYCLE_BIN/`. Leave unimplemented or potentially abandoned handoffs untouched and surface each to the Director under **Holds** with a concise summary of its request to confirm whether it remains active or is fit for `_RECYCLE_BIN/`.
4. **Tooling & Runtime Boundary Check:** Confirm sanctioned tooling source, schema, and fixture files remain confined to `Meridian Officer Exchange/Lattice/Tooling/`, and confirm non-authoritative runtime state remains confined to `.meridian_runtime/` with zero leakage into `Active Sources/`, `Meridian — Prose/`, or `BRAIN-EXPORT/` (retention of `.meridian_runtime/` itself inside the Drive-synced workspace is authorized by Director ruling as backup provenance and is not a leak).
5. **Single-Read Governance Size Check (`46 KB` Threshold):** Rely on `meridian-evals lint` (`L12`) when tooling is available—or manually measure durable governance, charter, protocol, and non-search/slice-only method files across `GEMINI.md`, `Meridian — Governance Sources/`, officer `Active Sources/`, and `Production Artifacts/` as fallback. Notify the Director whenever any durable file intended for a single read exceeds `46 KB` (`46,080` bytes) and therefore requires compression or cleanup.
6. **Index & Production-Folder Hygiene:** Verify `Characters — Current Dossier Index — CURRENT.md` matches live folders and filenames in `Meridian — Characters/`, and verify closed production folders in `Meridian — Prose/` carry accurate closure state without leftover scratch residue or duplicate reader exports.

---

## 5. Governing-File Bloat Pruning & Drift Flagging
Keep governing files lean without crossing substantive specialist ownership:

- **Direct Prune (Archibald executes):** Trim rolling release-history logs in `Canonical Registry` beyond the recent active window once full lineage is confirmed intact in `Governance Provenance`, and strip obsolete migration banners or accumulated multi-version release-history clutter from governing file headers without altering operative rules.
- **Bloat & Rule-Drift Flag (Archibald reports to Director / rightful owner):** Never rewrite specialist doctrine. Notify the Director whenever any single-read durable governance file exceeds `46 KB` (`46,080` bytes), flag governing files that accumulate illustrative examples or open-ended lists in violation of `Meridian — File Mutation & Publication Standard — CURRENT` (§2.5), flag **§2.7 Single-Home / Scope-Bleed Drift** whenever any governing charter, map, skill, or standard restates another authority's step-by-step procedures or machine-enforced schema enums in violation of its registered mandate in `Canonical Registry` and `File Mutation & Publication Standard §2.7` back to its rightful owner (or **Lattice** for shared system files), and flag overgrown character dossiers or mechanical sheets for owner-led compression (**Forge**) or consolidation (**Rufus**).

---

## 6. Execution, Verification & Reporting
Follow `Meridian — File Mutation & Publication Standard — CURRENT` for all file moves, edits, and readback checks, and respect the standing exclusions in `Archibald — Records Officer — Officer Charter — CURRENT` (including full exclusion of `CHRONOLOGY` files unless explicitly lifted by the Director).

On audit completion, return one concise report with four sections:
1. **Direct fixes applied** (relocations, index syncs, header/log trims)
2. **Staged in `_RECYCLE_BIN/`** (exact filenames and reason)
3. **Bloat & drift flags** (exact file, observed pattern including any `> 46 KB` single-read governance breach, `§2.5` examples/open lists, or `§2.7` single-home / scope-bleed drift, rightful owner or **Lattice** for shared system files)
4. **Holds** (any ambiguous authority, conflict, or unimplemented inbox handoff requiring Director decision)

If the audited scope is clean, state so in one line without ceremonial summary.
