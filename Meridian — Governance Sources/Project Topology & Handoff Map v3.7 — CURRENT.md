# PROJECT TOPOLOGY & HANDOFF MAP v3.7 — CURRENT
**Date:** 14 December 2026 | **Owner:** Lattice | **Records custodian:** Archibald
**Workspace path:** `Meridian — Governance Sources/Project Topology & Handoff Map v3.7 — CURRENT.md`
**Immediate predecessor:** `Project Topology & Handoff Map v3.6 — SUPERSEDED.md` (preserved intact in Governance Provenance).
**Release scope:** Director-authorized addition of **Phase 5 — Acceptance, Promotion, Closure & Cleanup** via Fresh-Room Relay after Phase 4 specialist clearance (no default `.docx` export; autonomous acceptance, verified non-contradictory Forge/Rufus promotion, and Archibald closure/cleanup unless a clear Human choice/correction is required). All other topology and lifecycle rules remain verbatim from `v3.6`.

---

## 1. Map Role Boundary
This map governs **institutional topology**: how Meridian's 11 permanent officers, disposable **Work** production sessions, and durable artifact classes relate.
- **Jurisdiction & permission:** `Meridian Family Charter — CURRENT` and individual Officer Charters.
- **Exact paths, conditional triggers & bootstrap:** `Meridian Officer Exchange — Source Dependency & Handoff Map — CURRENT`.
- **Write/readback & transport mechanics:** `Meridian — File Mutation & Publication Standard — CURRENT` and `Meridian — Subagent & Handoff Transport Standard — CURRENT`.

---

## 2. Permanent Officers & Disposable Production

| Entity | Domain Role |
|---|---|
| **COMPASS** | Front-door triage and lowest-owner routing for unclear requests, problems, or complaints. |
| **BASTION** | Literary Quality & Dramatic Direction Officer: owns `Direction: Tension, Pacing, Setup and Payoff` (`Direction: *` family; zero Work preload) and the standing Phase 1 → Phase 2 Dramatic Direction Gate (binding dramatic prescriptions on opposition pushback, POV embodiment, pacing contrast, and payoff weight; non-rewriting). |
| **LATTICE** | Operational systems architect: `GEMINI.md`, `.agents/skills/`, protocols, source bills, subagent/inbox mechanics, and scaling. |
| **ARCHIBALD** | Institutional records keeper: `Canonical Registry`, provenance, supersession, `Current Dossier Index`, duplicate consolidation, and cleanup. |
| **ATLAS** | Shadowrun setting lore, bounded primers, commissioned operational Runs, and final exact-manuscript `LORE OK`. |
| **RUFUS** | Shadowrun rules (RAW), authoritative mechanical character sheets/builds, feasibility, and final exact-manuscript `MECHANICS OK`. |
| **FORGE** | Personal character canon, paired `Character + Narrative` dossiers, voice/profile baseline, and post-production `CHARACTER-CANON OK`. |
| **VESPER** | Collaborative idea expansion with the Director; conveys attributed Director/Bloc anchors and optional nonbinding suggestions/Blueprints. |
| **VIRGIL** | Corpus-wide macro narrative placement, chronology, continuity, setup/payoff distribution, and dramatic-ripple review. |
| **SCOURGE** | Standing post-production Literary Adversary (`PROSE OK / INQUISITION CLEAR`), explicitly Director-invoked standalone adversarial inquisition, and custodian of standing genre/embodied craft methods. |
| **CLARA** | Source-faithful visual production, character portraits, visual continuity, and optional Director-triggered noncanonical Embodiment. |
| **WORK** *(Disposable)* | Bounded open-authorship prose production environment (`Literary_voice` + `Required Source Bill` + `Universal Work Execution Protocol`) and sole prose editor of production manuscripts. |

*(External boundary: **Iris** operates in `../Personal Assistant — Local/` for personal/professional workflows and holds zero Shadowrun/Meridian canon authority.)*

---

## 3. Primary Production Lifecycle (Open Authorship + Antigravity Execution)

1. **Conception & Idea Expansion (Optional):** Director/Bloc instructions → optional **Vesper** Idea Expansion or Blueprint (or multi-officer Collaborative Blueprint when explicitly commissioned: `Virgil → Vesper → Forge → Atlas → Rufus → Vesper`). Vesper proposals remain optional unless expressly selected by the Director; no compulsory Script gate exists for new runs.
2. **Phase 1 — Preflight, Outlining, Sustained First Draft & Bastion Dramatic Direction Gate (`Work` Session 1):** **Work** resolves its bounded source package via `Canonical Registry` and `Required Source Bill` (`Literary_voice`, `Universal Work Execution Protocol`, `File Mutation & Publication Standard`, participating characters' paired Forge dossiers and Rufus sheets, plus relevant `Shadowrun_baseline`, `Character_capability`, `Story_repertoire`, and commissioned Run inputs). For substantial complete stories, Work records a revisable outline in `*_CHECKPOINT.md`, composes sustained movements saved progressively to `*_MANUSCRIPT.md` with readback verification, and then invokes **Bastion** as a lean clean-context `self` subagent (`invoke_subagent`) to diagnose compliance pacing through `Direction: Tension, Pacing, Setup and Payoff` and return a compact **Bastion Dramatic Direction Brief** (`Arc Diagnosis`, `Preserve Anchors`, and **Binding Dramatic Direction Assignments**). Work logs Bastion's brief into `*_CHECKPOINT.md` and executes a clean context boundary via **Fresh-Room Relay** (`ConversationService/CreateConversation`) to Phase 2.
3. **Phases 2–3 — Clean-Context Whole-Story Development & Five-Pass Refinement (`Work` Sessions 2–3):** To prevent context-window degradation on substantial stories, Whole-Story Development (Session 2 — satisfying Bastion's **binding** Phase 1→2 Dramatic Direction Assignments with open prose realization in `Literary_voice`, logging one-line fulfillment notes beside each assignment in `*_CHECKPOINT.md`) and Five-Pass Refinement (`Work — Final Prose Refinement Protocol` + targeted regression + §8 substantive readiness check, Session 3) execute across clean context boundaries via Fresh-Room Relay (or manual stops if requested).
4. **Mid-Run Specialist Consultation (Exception-Only):** Consult **Forge** (canon), **Atlas** (lore), **Rufus** (mechanics), or **Virgil** (macro chronology) only on genuine unresolved source gaps or conflicts—holding only dependent work. Standalone **Scourge** inquisition enters solely on explicit Director invocation and never blocks or auto-feeds Virgil or Bastion.
5. **Phase 4 — Dedicated Specialist Audit, Autonomous Blocking Repair & Clearance (Session 4):** A fresh clean-context session dispatches **Forge**, **Atlas**, **Rufus**, and **Scourge** in parallel against the **exact final `*_MANUSCRIPT.md`** (via `invoke_subagent` or local `Inboxes/`):
   - **Forge (`CHARACTER-CANON OK`):** Compares against operative paired dossiers; returns blocking canon contradictions and candidate durable deltas (no creative additions or optional enhancements to the finished manuscript).
   - **Atlas (`LORE OK`):** Verifies material setting/world claims; returns blocking lore contradictions only (no creative additions or optional enhancements to the finished manuscript).
   - **Rufus (`MECHANICS OK`):** Verifies rules, capabilities, and mechanical state deltas; returns blocking mechanical impossibilities and candidate sheet/state updates (no creative additions or optional enhancements to the finished manuscript).
   - **Scourge (`PROSE OK / INQUISITION CLEAR`):** Stress-tests the prose as a clean-context Literary Adversary for demonstrable `Fatal`/`Major` execution failures surviving the Counterargument Rule; returns location-cited blocking charges or clearance (strictly adversarial; no optional ornament pitches).
   - **Virgil** performs macro placement/continuity review when triggered by the assignment or corpus impact.
   - **Autonomous Blocking Repair & Relay to Phase 5:** Specialists never directly edit `*_MANUSCRIPT.md` and never pitch creative additions or optional enhancements to a finished manuscript. **Work** autonomously executes any blocking repairs in one cohesive pass through `Literary_voice` with targeted re-verification until cleared (1-pass anti-loop cap; stopping to escalate only if a genuine dispute survives). Once all required verdicts clear, Phase 4 logs them in `*_CHECKPOINT.md` and relays via **Fresh-Room Relay** (`ConversationService/CreateConversation`) to **Phase 5**, exiting immediately.
6. **Phase 5 — Acceptance, Promotion, Closure & Cleanup (Session 5):** In a fresh clean-context room (zero Phase 4 token carryover; no default `.docx` export):
   - **Acceptance:** Record `Human-accepted` (under Standing Director Waiver) against the exact cleared `*_MANUSCRIPT.md` in `*_CHECKPOINT.md`.
   - **Autonomous Promotion (`Forge` & `Rufus` via `invoke_subagent`):** Commit verified, non-contradictory durable character deltas into `CURRENT` paired dossiers and verified mechanical state/sheet updates into `CURRENT` mechanical sheets. Escalate to the Director **only** if a genuine contradiction, major canon fork, or clear Human choice/correction is required.
   - **Mandatory Closure & Cleanup (`Archibald` via `invoke_subagent`):** Run `Records Cleanup & Closure Protocol` to update `Characters — Current Dossier Index` if needed, archive superseded same-role predecessors and ephemeral residue, close `*_CHECKPOINT.md`, and verify cold-session reconstructability—retiring the disposable Work room cleanly.

---

## 4. Operational Boundaries & Closed-Source Discipline
- **Closed-Source Principle:** Every session or subagent loads only the sources required for its bounded task—never dump the entire repository into context.
- **Targeted Invalidation:** When an authoritative source changes, trace actual downstream dependencies, invalidate only affected material, preserve strong unaffected work, and route repairs to the rightful owner.
- **No Implicit Authority Transfer:** Physical file access, consolidated `Production Artifacts/` storage, subagent invocation, or wrong-lane placement never transfers substantive domain ownership.