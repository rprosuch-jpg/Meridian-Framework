# FORGE — CHARACTER DOSSIER COMPRESSION GUIDE

**Version:** v1.0 — CURRENT | 16 December 2026
**Workspace path:** `Geminian Officer Exchange/Forge/Active Sources/Forge — Character Dossier Compression Guide v1.0 — CURRENT.md`
**Owner:** Forge — Character Officer · **Records custodian:** Archibald
**Status:** CURRENT — Director-authorized task-triggered conditional dependency (manual Director dossier-compression invocation only; zero default preload)
**Scope:** All Forge-owned paired `Character + Narrative` dossiers and standalone `Character` dossiers across the `Geminian/` repository.
**Paired Authorities:** `Forge — Character Officer — Officer Charter`, `Forge — Character Authority Architecture`, `Forge — Character Dossier Creation Guide`, and `File Mutation & Publication Standard`.

---

## 1. Purpose & Core Principle

Over multi-bloc campaigns, living dossiers naturally accumulate forensic detail, cross-section repetition, and cross-officer bookkeeping. Left unchecked, a `Narrative` dossier stops functioning as a **generative continuity constraint** and turns into a **plot transcript**—burying live character tensions and slowing down both human readers and downstream officers.

**The Golden Rule of Compression:**

> **Zero Canon Loss. Zero Redundancy. Strict Lane Separation. Governed by Necessity, Not Quotas.**

Every fact that matters to how a character thinks, speaks, acts, remembers, or is constrained must survive compression—living in **exactly one** home section, stripped of mechanical bookkeeping and audit scaffolding. Dossier length is dictated strictly by the **necessity of retained information**; complex, high-activity leads will naturally require more space than lighter supporting cast.

---

## 2. Activation Rule (Strictly Manual)

Compression is **not** a routine Phase 5 step and does **not** run on an automatic bloc cadence.

* **Manual Director Trigger Only:** A compression pass is executed **only** when the Director explicitly calls for one (when a dossier feels visibly bloated, repetitive, or weighed down by cross-officer clutter).
* **No Routine Churn:** During normal post-production promotion (Phase 5), Forge updates dossiers incrementally without triggering a full compression rewrite.

---

## 3. Two Separate Tracks: `Narrative` vs. `Character`

Because paired dossiers bloat in fundamentally different ways, they are governed by two distinct compression tracks:

### Track A — `Narrative` Dossier Compression (Primary Target)
* **How it bloats:** Chronological accumulation—recapping the same events across §1, §3, §4, and §5, turning §3 (Relationships) into a second timeline, and letting aged blocs remain full-paragraph plot transcripts.
* **Goal:** Condense aged history (older than the last 3 manuscripts), deduplicate facts into a single home section, and strip cross-officer bookkeeping while preserving full continuity fidelity for the latest 3 manuscripts.

### Track B — `Character` Dossier Hygiene (Rare, Surgical Pass Only)
* **How it bloats:** Event leakage—pasting plot-specific anecdotes into timeless personality/voice sections, leaving resolved temporary states in the baseline physical profile, or accumulating Rufus mechanical tags.
* **Goal:** Surgical cleanup only. Move plot anecdotes to `Narrative`, remove superseded temporary states, and merge duplicate behavioral bullets.
* **Hard Prohibition:** **Never** condense, summarize, or flatten core voice, speech cadence, cognitive habits, internal contradictions, refusal patterns, or negative canon.

---

## 4. Non-Negotiable Preservation Locks (What NEVER Gets Cut)

Compression must **never** erase, soften, or blur any of the following:

* **Latest-3-Manuscripts Fidelity Lock:** The **3 most recent completed manuscripts** remain **uncompressed**. Retain their full actionable continuity detail—specific scene beats, fresh relational shifts, active consequences, and immediate operational footing—so live momentum is never flattened.
* **The Aging-Out Rule:** Full compression into 1–2 line historical summaries applies **only** to manuscripts older than the latest 3. Before compressing an aged manuscript's §5 ledger entry, verify that any still-active consequence (unhealed injury, live antagonist, unpaid debt, or active relational shift) is safely carried in §3 or §4.
* **`[LOCKED]` Canon Facts:** Core identity, irreversible choices, kills/spares of named figures, and ratified character traits.
* **Explicit Non-Change Guardrails:** Statements preventing drift, moralization, or over-correction (e.g., *zero moral conversion*, *autonomy preserved*).
* **Knowledge Limits & Institutional Firewalls:** What the character explicitly **does not know** (e.g., hidden identities, unlinked conspiracies, `A ≠ B ≠ C` separations). These are high-value anti-leak locks and must stay razor-sharp.
* **Active Unresolved Threads (`[OPEN]`):** Hooks, active pursuers, pending appointments, and unresolved relational frictions.
* **Superseded States:** Guardrails preventing back-projection of newer gear, homes, aliases, or healed injuries into earlier chronology.

---

## 5. The Five Bloat Vectors (What to Cut in `Narrative` Passes)

When running a manual `Narrative` compression pass, systematically strip these five categories (respecting the **Latest-3-Manuscripts Fidelity Lock**):

| Bloat Vector | What It Looks Like | Action |
| :--- | :--- | :--- |
| **1. Cross-Section Repetition** | The same fight, injury, or conversation narrated in full across §1, §3, §4, and §5. | Assign the fact to **one** primary home section; reference it in 3–5 words elsewhere only if strictly needed. |
| **2. Cross-Officer Lane Bleed** | Exact round counts (`179 → 183/200`), micro-outlays (`−¥450`), mechanical codes (`16P AP -4`, `0P / 0S`, `Leadership 1→2` cue), or setting lore dumps. | Strip exact math and RAW tags. Keep only the **narrative state** (e.g., *right upper-arm tendon torn; four days off two-handed blade work*). Defer numbers to **Rufus**, lore to **Atlas**, macro-timelines to **Virgil**. |
| **3. Audit & Pipeline Clutter** | Manuscript line numbers (`L353–439`), exhaustive parentheticals listing `story-only` NPCs, and 10-bloc commit chains in the header. | Remove line citations and `story-only` lists from aged entries (those live in Phase 4 audits/checkpoints). Keep only the current commit and immediate anchor in the header. |
| **4. Relationship Chronologies** | Long bloc-by-bloc histories inside a single character's §3 entry. | Replace aged history with **Present State + Live Friction + Defining Turning Points**. Let §5 carry the timeline. |
| **5. Uncompressed Aged Blocs** | Manuscripts older than the latest 3 still carrying full-paragraph blow-by-blows. | Compress aged entries to concise, character-consequential beats once they sit outside the 3-manuscript window. |

---

## 6. Section-by-Section Blueprint (`Narrative` Dossier)

### Header
* **Keep:** Current `Status` with the **latest ratified commit/bloc**, Owner, and Paired Authorities.
* **Cut:** Multi-line historical commit chains stretching back 6+ blocs.

### §1. Current-Play Anchor & Arc Trajectory
* **Active Time Boundary & Current Footing:** Concise snapshot of where the character lives, current physical/operational status, and the immediate next-bloc bridge. Do *not* replay full choreography already logged in §5.
* **Earned Developmental Shifts:** Concise `From → To` bullets reflecting the character's trajectory without listing every intermediate bloc.
* **Explicit Non-Change:** Short, hard guardrails. Keep intact.

### §2. Origin & Formative Baseline
* Keep lean. Only touch if new canon reveals or alters origin facts.

### §3. Active Relationships & Standing Ties
* **Formula for Principals:**
  1. *Current standing & bond* (where they are right now).
  2. *Live tension / boundary* (what is currently unresolved or actively negotiated, preserving full nuance from the latest 3 manuscripts).
  3. *Defining turning points* (key anchor moments that explain how they got here, rather than a bloc-by-bloc recap).
* **Formula for Contacts, Allies & Antagonists:** Role, current posture, and active hook. Remove resolved or `story-only` minor figures once aged out.

### §4. Knowledge Limits, Material Anchors & Open Threads
* **Knowledge Limits:** Preserve every ignorance lock and institutional firewall verbatim or in crisp bullets.
* **Narrative Material & Identity Anchors:** Keep only **story-bearing** anchors (active SINs/aliases, current residence, signature gear/prosthetics, current injuries/restrictions). Strip ammo counts, minor repairs, and nuyen math (tag as *Rufus-governed*).
* **Active Unresolved Threads (`[OPEN]`):** Clean bulleted list of live hooks. Prune anything resolved in prior blocs.

### §5. Compressed Story Ledger
* **Latest 3 Manuscripts (Protected Window):** Kept **uncompressed** for full actionable continuity fidelity (still deduplicated from §1/§3/§4 where redundant and free of Rufus mechanical math).
* **Aged Manuscripts (4+ Manuscripts Ago):** Compress to **1–2 lines per bloc** (or per multi-bloc arc), recording **character-consequential beats only**—decisions, relational shifts, irreversible losses/gains, and major kills/spares.
* **Era Grouping (Optional for Long Campaigns):** Completed early arcs (10+ blocs old) may be grouped into tight era summaries if no longer in active play, provided all `[LOCKED]` consequences remain visible.

### §6. Superseded States (Do Not Back-Project)
* Short, scannable bullet list of retired homes, aliases, gear, and temporary states.
* Consolidate older healed injuries into clean summary lines rather than listing every faded bruise separately, while keeping current/recent injury transitions clear.

---

## 7. Repeatable Execution Workflow (SOP)

1. **Confirm Scope & Track:** Confirm whether the Director is requesting a Track A (`Narrative`) compression pass, a Track B (`Character`) surgical hygiene pass, or both.
2. **Pre-Compression Snapshot (Safety Guardrail):** For any major condensation pass, save a non-destructive pre-compression snapshot in `<Character>/Archive/` before overwriting `CURRENT`.
3. **Mark the Protected Window (`Narrative`):** Explicitly bracket the **3 most recent manuscripts** so their details remain uncompressed.
4. **Strip Clutter & Lane Bleed:** Remove Rufus mechanical bookkeeping (ammo counts, nuyen math, damage-track codes), Atlas lore dumps, and aged manuscript line citations (`L##–##`).
5. **Deduplicate & Condense Aged Material:**
   * Assign each fact a single home section.
   * Rewrite §3 relationships to *Current State + Live Friction + Defining Turning Points*.
   * Apply the **Aging-Out Rule** to §5 entries older than the latest 3 manuscripts (1–2 lines per bloc).
6. **Run the Canon-Loss Verification Checklist:**
   * [ ] Every `[LOCKED]` fact and Explicit Non-Change guardrail is intact.
   * [ ] The **latest 3 manuscripts** remain uncompressed and fully actionable.
   * [ ] Every still-active consequence from aged blocs is safely carried in §3 or §4.
   * [ ] Every Knowledge Limit and ignorance firewall is intact.
   * [ ] Every `[OPEN]` thread and active antagonist is intact.
   * [ ] Every Superseded State anti-back-projection rule is intact.
   * [ ] Zero Rufus mechanical bookkeeping or aged manuscript line numbers remain.
7. **Publish & Readback:** Write the updated dossier per the `File Mutation & Publication Standard` and verify clean readback before closing.

---

## 8. Quality Standards (Necessity Over Quotas)

Compression is **never** judged by arbitrary word-count caps or percentage reduction targets. A compressed dossier passes when it meets these three qualitative standards:

* **Information Necessity:** Every retained sentence earns its place by governing how the character thinks, feels, acts, or is constrained in current play.
* **Single-Home Clarity:** No recent or historical event is needlessly narrated in full across three or four separate sections.
* **Actionable Readability:** A writer or officer can quickly grasp the character's current footing, uncompressed 3-manuscript momentum, live tensions, and hard knowledge firewalls without wading through mechanical math or redundant recaps.
