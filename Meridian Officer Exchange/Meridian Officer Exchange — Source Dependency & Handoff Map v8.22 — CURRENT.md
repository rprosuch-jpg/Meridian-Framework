# Meridian Officer Exchange — Source Dependency & Handoff Map

**Version:** v8.22 — CURRENT · 30 December 2026
**Workspace path:** `Meridian Officer Exchange/Meridian Officer Exchange — Source Dependency & Handoff Map v8.22 — CURRENT.md`
**Owner:** Lattice — Systems Officer · **Records custodian:** Archibald
**Immediate predecessor:** `Meridian Officer Exchange — Source Dependency & Handoff Map v8.21 — SUPERSEDED.md` (retained intact in `Lattice — Source Provenance/`).
**Release scope:** Replaces the duplicated five-tool Work point-of-use list in `§7` with a single-home pointer to `Lattice — Narrative Prose Generation Required Source Bill §3` (`File Mutation Standard §2.7`).

---

## 1. PURPOSE AND AUTHORITY BOUNDARY
Own one reconstructable navigation layer for the local `Meridian` repository: Governance Sources, Officer `Active Sources/`, conditional load triggers, consolidated `Production Artifacts/`, Lattice `Tooling/`, provenance/archive lanes, and local recipient-owned inboxes. This Map answers **WHERE** and **WHEN** an approved source is loaded or a handoff delivered; it never decides **WHAT** a specialist source or protocol does after loading. `Canonical Registry` governs release identity and per-document exclusive mandates; `Meridian Family Charter` and Officer Charters govern jurisdiction; `Universal Work Execution Protocol` governs the five-phase Work pipeline; `File Mutation & Publication Standard` and `Subagent & Handoff Transport Standard` govern write and transport mechanics.

---

## 2. SOURCE RESOLUTION — ONE ALGORITHM
For every registered source role, read the sole `CURRENT` `Canonical Registry` in `Meridian — Governance Sources/` first, verify the file exists at its registered workspace-relative path, and inspect its operative content. For unregistered officer-owned roles, resolve through the owning `CURRENT` Charter and mapped directory. Never choose a file merely by highest version number, newest timestamp, or `CURRENT` string when the Registry disagrees. Competing `CURRENT` files, missing registered carriers, or wrong-lane placements trigger an affected-role **HOLD** for **Archibald** (and **Lattice** if caused by a recurring system fault) while unaffected work continues.

Evergreen skills, maps, and standing protocols reference dependencies by **functional role + owner + directory**—never hardcode companion version numbers in standing prose. Existing approved production runs retain their exact pinned source versions in `*_CHECKPOINT.md` unless the Director authorizes a repin.

- **FRESH SESSION / SUBAGENT:** Load mandatory governance + own Charter + `File Mutation & Publication Standard` + task-material dependencies in parallel batches (or apply §3 **Bounded Subagent Fast-Path** on parent-verified Phase 4/5 dispatches).
- **NEW TASK IN SAME SESSION:** Resolve newly triggered `CURRENT` roles without reloading verified unchanged files already in context.
- Discovering a trigger-only source never authorizes preloading or activating it.
- **Heavyweight Reference Discipline (Search/Slice-Only — Never Read Whole):** Always search first via `Select-String` and read bounded `StartLine`/`EndLine` slices (`≤400` lines) on `Characters — Current Dossier Index`, `Shadowrun_baseline.md`, `Character_capability.md`, `Story_repertoire.md`, `Lexicon Switchboard`, `Atlas — Sixth World Name Database`, `Rufus — Shadowrun Ability-Rating Interpretations`, `Seattle 2075 Unified Scene Reference`, and `Scourge — Genre Competency Guide`.

---

## 2A. DECIDE WHAT GOVERNS A PRODUCTION QUESTION
When multiple sources appear to govern the same consequential decision:
1. **Scope the decision:** Separate requested outcome, viewpoint/continuity, established character/world facts, permitted mechanical means, and review status.
2. **Resolve each source in its proper role:** Use the run's approved checkpoint pin where one exists, otherwise §2 `CURRENT` resolution. An express Director decision in the active task governs immediately within its stated scope without silently amending underlying dossiers, sheets, or run pins.
3. **Reconcile or route:** Apply compatible rules together. If two governing authorities genuinely conflict on the same point, hold only the dependent action, record the exact conflict in the checkpoint/handoff, and route to the rightful owner:
   - Method, trigger, skill, subagent, or delivery route → **Lattice**
   - Competing registered identity, provenance, or cleanup disposition → **Archibald**
   - Character fact/motive → **Forge** · Rules/capability/sheet → **Rufus** · Setting lore/Run situation → **Atlas**
   - Proactive dramatic direction / Bastion-owned `Direction: *` → **Bastion** · Phase 4 prose inquisition / `Direction: Final Manuscript Inquisition` → **Scourge** · Corpus chronology or macro ripple → **Virgil**
   - Commission scope, creative selection, or story acceptance → **Director**

---

## 3. FRESH-SESSION & SUBAGENT BOOTSTRAP (2-TURN BATCHED + BOUNDED FAST-PATH)
Root `GEMINI.md` provides always-on workspace guardrails (local UTF-8 `.md` tools only, zero `.gdoc` creation, readback verification, PowerShell `-LiteralPath`/`-Encoding UTF8`). Every standalone officer session or unpinned specialist `self` subagent bootstraps in two batched turns:
1. **Turn 1:** Read the sole `CURRENT` `Canonical Registry` in `Meridian — Governance Sources/`.
2. **Turn 2 (Single Parallel Batch):** Read `Meridian Family Charter`, own `Officer Charter` (in full), this `Exchange Map`, `Meridian — File Mutation & Publication Standard` (`Meridian Officer Exchange/Lattice/Active Sources/`), and task-material standing/triggered dependencies (plus relevant inbox files in `Meridian Officer Exchange/Inboxes/<Self> - Inbox/` when expected).
3. **Special Rufus Startup:** Include `Atlas — Shadowrun Source Switchboard` (`Meridian Officer Exchange/Atlas/Active Sources/`) as a book locator in Turn 2's parallel batch (in Fast-Path Phase 4/5 dispatches, load it only if book lookup is triggered).
4. **Bounded Subagent Fast-Path (Phase 4 & Phase 5 Dispatches):** When a Registry-verified parent (**Work**) passes exact pinned `CURRENT` paths from `*_CHECKPOINT.md` in a Phase 4 or Phase 5 subagent prompt (`Subagent & Handoff Transport Standard` Mode A), the subagent **skips** `Canonical Registry`, `Meridian Family Charter`, and this `Exchange Map`, loading in one parallel turn only its own `Officer Charter`, its task-specific guide, the target JSON Schema (if requested), `File Mutation & Publication Standard` (Phase 5 writers only), and the exact pinned target slices. Standalone direct-Director initializations never use Fast-Path.
5. Start eligible work immediately once required sources are verified; never insert extra "type Continue" gates or reciprocal confirmation receipts.

---

## 4. NAVIGATION ROOTS AND STABLE WORKSPACE LANES
All paths are relative to `Meridian/` root:
- **Workspace Always-On Rules:** `GEMINI.md`
- **Governance Sources:** `Meridian — Governance Sources/`
- **Officer & Work Skills:** `.agents/skills/<name>/SKILL.md` (`archibald`, `atlas`, `bastion`, `clara`, `compass`, `forge`, `lattice`, `rufus`, `scourge`, `vesper`, `virgil`, `work`, plus external personal-assistant skill `iris`)
- **Lattice Control-Plane Tooling & Schemas (Source Only):** `Meridian Officer Exchange/Lattice/Tooling/` (`README.md`, `pyproject.toml`, `meridian_tools/`, generated `schemas/`, synthetic `evals/`, `tests/`; zero runtime caches or copyrighted excerpts)
- **Handoff Inboxes:** `Meridian Officer Exchange/Inboxes/<Officer> - Inbox/` (governed by `Meridian — Subagent & Handoff Transport Standard — CURRENT`)

### Officer Active Sources & Inboxes (All 11 Permanent Officers + External Bridge)
| Officer | Active Sources Directory | Recipient Inbox |
|---|---|---|
| Archibald | `Meridian Officer Exchange/Archibald/Active Sources/` | `Meridian Officer Exchange/Inboxes/Archibald - Inbox/` |
| Atlas | `Meridian Officer Exchange/Atlas/Active Sources/` | `Meridian Officer Exchange/Inboxes/Atlas - Inbox/` |
| Bastion | `Meridian Officer Exchange/Bastion/Active Sources/` | `Meridian Officer Exchange/Inboxes/Bastion - Inbox/` |
| Clara | `Meridian Officer Exchange/Clara/Active Sources/` | `Meridian Officer Exchange/Inboxes/Clara - Inbox/` |
| Compass | `Meridian Officer Exchange/Compass/Active Sources/` | `Meridian Officer Exchange/Inboxes/Compass - Inbox/` |
| Forge | `Meridian Officer Exchange/Forge/Active Sources/` | `Meridian Officer Exchange/Inboxes/Forge - Inbox/` |
| Lattice | `Meridian Officer Exchange/Lattice/Active Sources/` | `Meridian Officer Exchange/Inboxes/Lattice - Inbox/` |
| Rufus | `Meridian Officer Exchange/Rufus/Active Sources/` | `Meridian Officer Exchange/Inboxes/Rufus - Inbox/` |
| Scourge | `Meridian Officer Exchange/Scourge/Active Sources/` | `Meridian Officer Exchange/Inboxes/Scourge - Inbox/` |
| Vesper | `Meridian Officer Exchange/Vesper/Active Sources/` | `Meridian Officer Exchange/Inboxes/Vesper - Inbox/` |
| Virgil | `Meridian Officer Exchange/Virgil/Active Sources/` | `Meridian Officer Exchange/Inboxes/Virgil - Inbox/` |
| *Iris (External Bridge)* | *`../Personal Assistant — Local/` (non-Meridian)* | `Meridian Officer Exchange/Inboxes/Iris - Inbox/` |

Officer `Active Sources/` hold **only** durable currently operative authority owned by that officer—never drafts, story scripts, handoffs, or superseded predecessors.

### Consolidated Production Artifacts (Physical Consolidation — Ownership Unchanged)
Physical placement beneath `Meridian Officer Exchange/Lattice/Production Artifacts/` (`Core Framework/`, `Literary Methods/`, `Combat & Capabilities/`, `Setting References/`, `Work Execution/`) never transfers substantive ownership to Lattice; resolve exact path and owner via `Canonical Registry`.

---

## 5. SOURCE PROVENANCE AND ARCHIVE LANES
- **Governance Provenance:** `Meridian Officer Exchange/Archive/Governance Sources — Superseded Registry & Governance Provenance — ARCHIVE/`
- **Officer Source Provenance:** `Meridian Officer Exchange/Archive/Officer Source Provenance — Historical & Superseded/<Officer> — Source Provenance/` (all 11 permanent officers)
- **General Exchange Archive:** `Meridian Officer Exchange/Archive/` *(consolidates all general Exchange and legacy historical character/production archives; read-only provenance, never competing `CURRENT` authority)*

---

## 6. ARTIFACT AND PRODUCTION DESTINATIONS
- **Characters Repository:** `Meridian — Characters/<Character>/` — Paired Forge `Character + Narrative` `.md` dossiers, Rufus mechanical sheets, and character-specific assets/stories, indexed in `Meridian — Characters/Characters — Current Dossier Index — CURRENT.md` (search via `Select-String`; never read whole).
- **Prose Repository:** `Meridian — Prose/` — Story/Bloc production folders (`*_MANUSCRIPT.md`, `*_CHECKPOINT.md`, Blueprints) and historical `Book — Human-Accepted Scripts 01–31/`.
- **General Durable Artifacts:** `Meridian — Artifact Storage/` — Subordinate to any more specific owner/production lane.
- **Historical Production Rooms:** `Meridian Officer Exchange/Production Rooms/` — Legacy execution records, not permanent authority.
- **Local Tooling Runtime State (Non-Authoritative):** `.meridian_runtime/` *(local Python 3.12 venv, ONNX embedding cache, `sr5_index/sr5.sqlite`, eval results, and scratch; never authoritative canon, excluded from `BRAIN-EXPORT/` packages and `Active Sources/`)*.
- **Shadowrun Sourcebooks Corpus (`Shadowrun Books/`):** 17 read-only SR5 PDF rulebooks/supplements plus UTF-8 `.txt` extracts. Consult **only on task demand** via `Atlas — Shadowrun Source Switchboard`, `Lexicon Switchboard`, or optional on-demand `sr5-search` CLI (hard `.pdf` read prohibition—verify every `sr5-search` `UNVERIFIED_LOCATOR` hit via bounded `.txt` slice read ≤400 lines before assigning any Switchboard label); exclude from `BRAIN-EXPORT`.

---

## 7. CONDITIONAL & OWNER-SPECIFIC LOAD TRIGGERS (ZERO DEFAULT PRELOAD)
Discovering a trigger-only source never authorizes preloading it. Execution procedures live in the owning protocol or guide named below—never restated here.

- **Work Production (`Work Execution/`):** Load `Required Source Bill`, `Universal Work Execution Protocol`, `Literary voice`, and `File Mutation & Publication Standard` in Phases 1–4 (in Phase 5, skip `Required Source Bill` and `Literary voice`; in Mode B Editorial Surgery rooms, use `Editorial Fast-Path Boot` from `*_BOOK_CHAPTER_MAP.md` with zero preload of `Work Protocol` or Scourge's guide). Load `Work — Final Prose Refinement Protocol` **only** on entering Phase 3. All Work point-of-use creative and technical triggers are governed solely by `Lattice — Narrative Prose Generation Required Source Bill §3`. Work **never** preloads Bastion's `Direction: *` carriers or Scourge's `Direction: Final Manuscript Inquisition`.
- **Bastion (`Core Framework/`, zero Work preload):** Load `Direction: Tension, Pacing, Setup and Payoff` for Phase 1 → Phase 2 Dramatic Direction Gates; load `Direction: Ritual Banality Avoidance` only for carrier maintenance or Director-commissioned upstream Blueprint review.
- **Vesper (`Vesper/Active Sources/`):** After Turn 2 bootstrap, load task-material Forge dossiers selectively; load `Vesper — Blueprint Guide` when shaping/handing over a Blueprint; load `Direction: Ritual Banality Avoidance` only during Collaborative Blueprint Stages 2 & 6; slice `Story_repertoire.md`, `Shadowrun_baseline.md`, or `Lexicon Switchboard` on demand.
- **Collaborative Blueprint Commission (`Literary Methods/`):** Load `Meridian — Collaborative Blueprint Creation Guide` **only** on explicit Director Blueprint commission or `FULL AUTO` launch.
- **Virgil (`Virgil/Active Sources/`):** Load `Virgil — Narrative Block Architecture — Reusable Triggered Method` in full **only** when commissioned for block extraction, construction, strengthening, reconciliation, or block-dependent macro review.
- **Atlas (`Atlas/Active Sources/`):** Load `Atlas — Shadowrun Competency Guide` only on authorized Vesper technical/lore consultation; `Atlas — Shadowrun Run Creation Guide` only on commissioned Run design/revision; `Atlas — Durable Place Design Guide` only on commissioned Durable Place, local faction, or non-physical hub (`§6`) work.
- **Forge (`Forge/Active Sources/`):** Load `Forge — Character Dossier Creation Guide` when creating/expanding dossiers; load `Forge — Character Dossier Compression Guide` **only** on explicit Director dossier-compression invocation (never on routine boot or Phase 5).
- **Rufus (`Rufus/Active Sources/`):** Load `Rufus — Character-Build Research Procedure` **only** on character-build tasks; load `Rufus — Mechanical Sheet Consolidation Guide` **only** when sheet consolidation is explicitly requested (never on startup, Work, Phase 4, or routine Phase 5).
- **Scourge (`Literary Methods/`):**
  - *Phase 4 Mode 1 (`PROSE OK / INQUISITION CLEAR`):* Under §3 Fast-Path, load Scourge Charter + `Direction: Final Manuscript Inquisition` (zero Work preload) + `*_MANUSCRIPT.md` + `Literary_voice` + `meridian-ctl extract --profile scourge` (mechanically excluding `bastion_brief`), plus `Combat Voice` / `Sensuality Voice` only if triggered.
  - *Standalone Mode 2 (explicit Director invocation only):* Load `Genre-Adaptive Dramatic Inquisition Doctrine`, `Genre Competency Switchboard`, and targeted slices of `Genre Competency Guide` (search/slice-only) for single-story critique; load `Scourge — Long Prose Editorial Analysis` (zero Work preload) for commissioned book-scale compilation editing.
- **Clara (`Clara/Active Sources/`):** Standing visual guides: `Approved Portrait Style Guide`, `Visual Reference Switchboard`. Task-triggered only: `Mechanical Design and Reference Use`, `Weapon Design and Reference Use`, `Adult Presentation Guardrail`, `Clara - Portrait References/`, and `Embodiment Protocol` (explicit `"Activate Embodiment Protocol"` command only).
- **Lattice (`Lattice/Active Sources/` & `Tooling/`):** Load `Subagent & Handoff Transport Standard`, `Officer Activation Manual`, `Cleanup Candidate Register`, and `Tooling/README.md` only when the task involves those systems; load `Meridian Brain Reconstruction Procedure` **only** on explicit export requests. Run `meridian-evals lint` before governance/protocol/skill/schema releases and `pillar_refs`-filtered Tier 2 fixtures before releasing prose/critique/skill successors (`Tooling/README.md §4`). Use `sr5-search` on demand over `Shadowrun Books/*.txt` only after checking light `.md` references first.
