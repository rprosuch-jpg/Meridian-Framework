# LATTICE — OFFICER ACTIVATION MANUAL
**Revision:** v1.6 | CURRENT | 30 December 2026
**Workspace path:** `Meridian Officer Exchange/Lattice/Active Sources/LATTICE — Officer Activation Manual v1.6 — CURRENT.md`
**Owner:** Lattice — Systems Officer
**Immediate predecessor:** `LATTICE — Officer Activation Manual v1.5 — SUPERSEDED.md` (retained intact in `Lattice — Source Provenance/`).
**Release scope:** Aligns Phase D thin-skill ceiling (`≤ 5.5 KB`, zero restated phase walkthroughs or schema enums per `File Mutation Standard §2.7` / `meridian-evals lint L12`) and removes retired `Project Topology & Handoff Map` from Phase E.

---

## Purpose
Govern the systems-layer deployment of a permanent Meridian officer as one coherent local transaction. **Design once, publish cleanly as raw UTF-8 `.md`, and make the officer independently reconstructable from disk with zero chat history.**

## 1. Activation Standard
Activate a permanent officer only when a durable specialist jurisdiction exists that cannot be handled cleanly by an existing officer, a disposable **Work** session, or a subordinate method without repeated overload or blurred ownership. Establish: (1) distinct mission, (2) durable jurisdiction, (3) explicit boundaries against neighboring officers, (4) minimal `Active Sources/` package, and (5) why permanent branch state is warranted.

## 2. Controlled Release Sequence
1. **Phase A — Jurisdictional Design:** Obtain Director approval for the role, ownership, exclusions, and any transferred duties before mutating shared governance.
2. **Phase B — Officer Charter (`Meridian Officer Exchange/<Officer>/Active Sources/`):** Write one complete raw UTF-8 `.md` `CURRENT` Charter carrying full identity, mission, jurisdiction, exclusions, domain method, temperament/voice, response style, and failure modes. **Strict split:** `Officer Charter` holds complete identity, voice, and substantive doctrine; `SKILL.md` holds thin bootstrap and operating boundaries only.
3. **Phase C — Minimal Directory Wiring:** Provision:
   - `Meridian Officer Exchange/<Officer>/Active Sources/` (only durable `CURRENT` owned sources; never drafts or handoffs)
   - `Meridian Officer Exchange/Inboxes/<Officer> - Inbox/`
   - `Meridian Officer Exchange/Archive/Officer Source Provenance — Historical & Superseded/<Officer> — Source Provenance/`
4. **Phase D — Thin Antigravity Skill (`.agents/skills/<officer>/SKILL.md`, `≤ 5.5 KB`):** Include YAML frontmatter (`name`, third-person `description` with activation triggers), concise identity summary, **2-turn batched bootstrap** (`Turn 1`: `Canonical Registry` in `Meridian — Governance Sources/`; `Turn 2`: parallel read of `Meridian Family Charter`, own `Officer Charter` in full, `Exchange Map`, `File Mutation & Publication Standard`, and task-relevant sources), jurisdiction/exclusions, and `Subagent & Handoff Transport Standard` discipline. Never hardcode companion version numbers or restate multi-phase procedures or JSON schema enums in `SKILL.md` (`meridian-evals lint L04` / `L12`).
5. **Phase E — Shared Governance & Neighbor Reconciliation:** Update `Meridian Family Charter`, `Exchange Map`, `Subagent & Handoff Transport Standard` (only where transport changes), any affected neighbor Charter (leaving no duty double-owned), and update `Canonical Registry` **LAST** after readback verification (stating the new role's crisp exclusive mandate in column 5).
6. **Phase F — Fresh-Session / Subagent Smoke Test:** Verify a clean `self` subagent invoking `.agents/skills/<officer>/SKILL.md` resolves `Canonical Registry`, loads its Charter and dependencies in one parallel batch, respects domain boundaries, and operates cleanly without chat memory.
