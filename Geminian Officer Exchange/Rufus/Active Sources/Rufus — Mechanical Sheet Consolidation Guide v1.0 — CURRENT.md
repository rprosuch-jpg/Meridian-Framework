# RUFUS — MECHANICAL SHEET CONSOLIDATION GUIDE

> **Purpose:** Governs consolidation of mechanical character sheets into single-state operative records and specifies their in-place post-consolidation structure while archiving historical audit ledgers without loss of mechanical resolution.
> **Last change:** Published v1.0 as CURRENT task-triggered Rufus active source per Director authorization (21 December 2026).

Version: v1.0 | Status: CURRENT | Date: 21 December 2026 | Owner: Rufus | Custodian: Archibald | Path: Geminian Officer Exchange/Rufus/Active Sources/Rufus — Mechanical Sheet Consolidation Guide v1.0 — CURRENT.md | Predecessor: none | Trigger: Requested mechanical sheet consolidation only (zero default preload on startup, Work, Phase 4, or routine Phase 5) | Reader class: R1

---

## §0 DEFINITIONS
Terms in CAPITALS carry these meanings throughout. No synonyms.
- **OPERATIVE SHEET:** the single authoritative mechanical character file in `Geminian — Characters/<Character>/` loaded by Work and Rufus to resolve current capabilities, limits, possessions, finances, and condition.
- **PROVENANCE LEDGER:** the companion read-only archive file at `Geminian — Characters/<Character>/Archive/<Character> — Mechanical Ledger Provenance — ARCHIVE.md` holding historical story-by-story reconciliation blocks, cryptographic file hashes, line citations, and post-consolidation Phase 5 audit receipts.
- **PRE-CONSOLIDATION SNAPSHOT:** an unmodified backup copy of an OPERATIVE SHEET written to `Geminian — Characters/<Character>/Archive/<Character> — Mechanical Sheet — PRE-CONSOLIDATION SNAPSHOT — <YYYY-MM-DD>.md` prior to executing a consolidation pass.
- **LAST-RECONCILED HEADER:** section `§00` of an OPERATIVE SHEET recording the latest accepted manuscript anchor, current condition damage, current Edge, active transient modifiers or timers, and current verified liquid nuyen balance.
- **MECHANICAL RESOLUTION STATE:** the complete closed set of active Fifth Edition rules parameters, derived statistics, possessions, legal exposures, financial balances, contacts, queued advancements, approved house rules, BESPOKE PORTRAYAL CONSTRAINTS, and MILESTONE LOCKS required to adjudicate any action or Phase 4 audit without consulting the PROVENANCE LEDGER.
- **NON-OPERATIVE CONTENT:** historical reconciliation overlays superseded by current ratings, narrative plot or dialogue recaps, forensic pipeline metadata, zero-delta statements, superseded character-creation point-allocation worksheets, and generic literary portrayal prose.
- **BESPOKE PORTRAYAL CONSTRAINT:** a character-specific mechanical boundary on physical or sensory depiction derived from an approved rule deviation that cannot be inferred from standard Fifth Edition rules or `Character_capability`.
- **MILESTONE LOCK:** a single-line chronological record (`bloc_id | mechanical_delta`) in `§10` of an OPERATIVE SHEET marking when a permanent post-creation mechanical change took effect, preventing back-projection into earlier chronology.
- **FAILURE SIGNATURE:** a detectable property of output indicating that a rule in this guide was not met.

---

## §1 SCOPE AND ACTIVATION
- **1.1** READER CLASS is R1. Work **MUST NOT** load this guide or any PROVENANCE LEDGER. Rufus **MUST** load this guide only when mechanical sheet consolidation is requested and **MUST NOT** preload it on session startup, Phase 4 verification, or routine Phase 5 promotion.
- **1.2** WHEN the Director requests mechanical sheet consolidation or authorizes a scaling consolidation handoff: Rufus **MUST** load this guide and execute `§5.1` across the specified OPERATIVE SHEETS.
- **1.3** WHEN Phase 4 exact-manuscript verification is active: Rufus **MUST NOT** execute sheet consolidation or mutate any OPERATIVE SHEET, per `Rufus — Rules & Mechanics Officer — Officer Charter` (Owner: Rufus · `Narrative-Facing Delivery & Final Production Verification` · item `2`).
- **1.4** Once an OPERATIVE SHEET has been consolidated under `§5.1`, subsequent Phase 5 promotions **MUST** preserve its `§3` single-home structure via targeted in-place edits (`§5.2`) and **MUST NOT** prepend or append full-story reconciliation blocks to the OPERATIVE SHEET.

---

## §2 TWO-FILE SEPARATION AND SIZE INVARIANT
- **2.1** Every consolidated character mechanical record consists of two files:
  - `OPERATIVE SHEET` in `Geminian — Characters/<Character>/` (active production input; preserves existing registered filename unless the Director authorizes rename and Archibald index synchronization).
  - `PROVENANCE LEDGER` in `Geminian — Characters/<Character>/Archive/` (zero preload in Work, Blueprints, Phase 4, or routine Phase 5 reads; consulted only on explicit audit or conflict investigation).
- **2.2** WHEN an OPERATIVE SHEET is consolidated or updated in Phase 5: total file size **MUST** remain at or below `42,000` bytes so one `read_file` call returns the entire file without `46,080`-byte truncation; UNLESS a character's irreducible MECHANICAL RESOLUTION STATE after removing all NON-OPERATIVE CONTENT exceeds `42,000` bytes, in which case Rufus **MUST** report the exact byte count to Lattice and the Director rather than dropping MECHANICAL RESOLUTION STATE.
  - FAILURE SIGNATURE: an OPERATIVE SHEET exceeding `42,000` bytes while containing any NON-OPERATIVE CONTENT, or any loss of MECHANICAL RESOLUTION STATE to meet a byte target.
- **2.3** Companion standalone vehicle or drone sheets in `Geminian — Characters/<Character>/` **MUST** be referenced by exact workspace-relative path in `§07` of the OPERATIVE SHEET and **MUST NOT** have their full stat blocks duplicated inline.

---

## §3 CLOSED SCHEMA AND MANDATORY PRESERVATION DOMAINS
WHEN consolidating an OPERATIVE SHEET: Rufus **MUST** structure the file into the closed section order below and **MUST** preserve 100 percent of active MECHANICAL RESOLUTION STATE across every domain, storing each fact in one section only:

| Section ID | Mandatory Closed Content Domain |
|---|---|
| Header | Character identifier · lifecycle status · Fifth Edition designation · substantive owner (`Rufus`; character canon `Forge`) · exact workspace-relative path to `PROVENANCE LEDGER`. |
| `§00` | LAST-RECONCILED HEADER (`10` lines maximum): latest accepted manuscript filename · in-world timeline point · owning checkpoint path · current Physical, Stun, and Overflow damage · current and maximum Edge · active sustained effects, medical restrictions, or recovery timers · verified liquid nuyen balance with active accounting-scope qualifier · active partitioned team floats or time-bounded custodial tokens. |
| `§01` | Physical Envelope and Attributes: metatype · sex · age · explicit height and weight (governed by `Rufus — Rules & Mechanics Officer — Officer Charter` · Owner: Rufus · `Forge–Rufus Shared Dossier Stewardship & Height/Weight Rule`) · pre-transition and post-transition physical boundary if altered post-creation · Awakened or mundane status · base, augmented, and maximum ratings for Body, Agility, Reaction, Strength, Willpower, Logic, Intuition, Charisma, Edge, Magic or Resonance, and exact Essence to full decimal precision. |
| `§02` | Derived Statistics, Limits, and Monitors: Physical, Mental, Social, and Astral limits · Physical, Stun, and Overflow condition monitor totals · Initiative across all operative modes (Physical · Augmented Reality · cold-sim Virtual Reality · hot-sim Virtual Reality · Astral) · Defense pool · Soak pool per unarmored and worn-armor configuration · Composure · Judge Intentions · Memory · Lift and Carry · Movement rates · mechanical Reputation totals. |
| `§03` | Skills and Specializations: intact Skill Groups · individual Active skills · Knowledge skills · Language skills · specializations · linked attributes · precomputed operative dice pools. |
| `§04` | Qualities, Martial Arts, and Adjudicated Triggers: all Positive Qualities · all Negative Qualities · martial arts styles and maneuvers · active mechanically adjudicated behavioral or stress triggers · exact dice, limit, or action modifiers · evidence classification per `Rufus — Rules & Mechanics Officer — Officer Charter` (Owner: Rufus · `Source & Evidence Standard`). |
| `§05` | Awakened, Resonance, Matrix, and Augmentation Subsystems: every populated subsystem from this closed set (unpopulated subsystems stated as absent in one line): (a) Magic or Resonance: Tradition · Drain formula and pool · spirit roster and possession or materialization mechanics · Initiate or Submersion Grade · learned Metamagics or Echoes with exact resolution formulas · Spells, Rituals, Adept Powers, or Complex Forms with category, range, duration, and Drain or Power Point values · Foci with Force, category, bonding status, active schema, and astral exposure rules; (b) Matrix or Rigging: all owned primary and backup Cyberdecks, Rigger Command Consoles, and Commlinks · Device Rating · attribute array and current default assignment · program slot capacity · complete owned program roster · permanent and current device condition boxes · default wireless or wireline operating mode; (c) Augmentations: every implanted item · grade · exact Essence cost · Capacity `[used/total]` · wireless bonus and default state · approved implant-compatibility rulings. |
| `§06` | Weapons, Armor, and Combat Resolution: every owned weapon · bespoke multi-mode transformation mechanics and shared-ammunition rules · attack dice pool · Accuracy or limit · Damage Value · Armor Penetration · firing modes · Recoil Compensation · ammunition capacity · installed accessories · every owned armor item · modification items · stacking and encumbrance legality · social or concealment profile. |
| `§07` | Identities, Licences, Vehicles, and Equipment Custody: every active System Identification Number with rating, cover name, and custodial location · every linked licence · every explicit unlicensed legal-exposure gap on restricted or forbidden possessions · retired or burned identity locks · path references to standalone vehicle sheets · lifestyle tier and payment coverage · carried and stowed equipment · tracked ammunition and consumables (subject to `Rufus — Rules & Mechanics Officer — Officer Charter` · Owner: Rufus · `Narrative-Facing Delivery & Final Production Verification` · item `3`). |
| `§08` | Mechanical Contacts: identifier · Connection rating · Loyalty rating · functional archetype · bespoke mechanical fee, availability, or access rules. |
| `§09` | Finances, Karma, and Advancement Queue: verified liquid nuyen balance · separately held mission floats or bearer credsticks · active debt balances or debt-closure locks · unspent Karma or Director earned-advancement governance state · every `QUEUED` or `UNSPENT` advancement candidate · every `OPEN ADJUDICATION` item. |
| `§10` | Bespoke Portrayal Constraints, House-Rule Pins, and Milestone Locks: outputs of the `§4.2` BESPOKE PORTRAYAL CONSTRAINT engine · ratified Director house-rule or exception pins · chronological MILESTONE LOCKS (`bloc_id | mechanical_delta`) for every permanent post-creation change to attributes, skills, Initiation grade, Magic, Essence, augmentations, primary hardware, or physical envelope. |

---

## §4 FORMATTING, PROHIBITED CONTENT, AND PORTRAYAL ENGINE

### §4.1 Disposition of Non-Operative Content and Formatting Prohibitions
- **4.1.1** WHEN consolidating an OPERATIVE SHEET: Rufus **MUST** relocate or strip NON-OPERATIVE CONTENT according to this closed table:

| Non-Operative Content Pattern | Required Action | Failure Signature |
|---|---|---|
| Chronological multi-story overlay blocks prepended or appended outside `§00`–`§10`, or un-updated character-creation ratings contradicted by later overlays | Fold verified post-overlay values into `§00`–`§10`; move historical overlay blocks verbatim to `PROVENANCE LEDGER` | More than one reconciliation header in the OPERATIVE SHEET, or any base section contradicting `§00` |
| Narrative recaps of scene actions, plot investigations, conversations, travel routes, or emotional reactions | Delete from OPERATIVE SHEET (owned by Forge `Narrative` dossier and story checkpoints); retain resulting MECHANICAL RESOLUTION STATE only | Sentences in the OPERATIVE SHEET narrating past plot events rather than stating current mechanical parameters |
| Cryptographic file hashes, manuscript word or byte counts, manuscript line citations, Phase 4 verdict lists, and legacy cloud identifiers for prior stories | Relocate verbatim to `PROVENANCE LEDGER`; retain only latest manuscript and checkpoint identifiers in `§00` | Cryptographic hashes, prose line numbers, or byte counts from prior stories inside the OPERATIVE SHEET |
| Zero-delta statements reporting that attributes, skills, condition tracks, Edge, Karma, or items did not change in a story | Delete from OPERATIVE SHEET | Statements in `§00`–`§10` enumerating unchanged ratings from a completed story |
| Character-creation priority-point worksheets, leftover creation-cash warnings, and full-sentence addition formulas | Preserve creation baseline in `Archive/`; record one creation-method tag in `§10`; format pools as structured rows | Multi-sentence creation-budget arithmetic or `"do not sum historical cash"` warnings inside `§01`–`§09` |
| Multi-paragraph prose portrayal essays or personality descriptions | Delete generic portrayal prose and character biography; retain only `§4.2` engine outputs in `§10` | Multi-sentence literary choreography advice or personality traits duplicating `Character_capability` or Forge `Character` dossiers |

- **4.1.2** Rufus **MUST** restrict Markdown `#` prefixes exclusively to structural headings (`Title`, `§00`–`§10`, and named subsections) and **MUST** encode multi-field mechanical entries as pipe-delimited lines (`|`), middle-dot lists (`·`), or Markdown tables rather than full-sentence prose paragraphs.
  - FAILURE SIGNATURE: `#` heading prefix on body data paragraphs, or restatement of the same numeric statistic across more than one section of the OPERATIVE SHEET.

### §4.2 Engine — Bespoke Portrayal Constraint Derivation
- **Function:** Retain on the OPERATIVE SHEET only character-specific mechanical boundaries on physical or sensory depiction that cannot be derived from standard Fifth Edition rules or `Character_capability`.
- **Variables:** `capability_id` · `activating_condition` · `mechanical_boundary` · `prohibited_depiction`.
- **Value source:** Approved bespoke items, custom traditions or metamagics, implant-interaction rulings, and adjudicated behavioral triggers in the character's verified mechanical record.
- **Derivation:**
  - WHEN an approved capability deviates from standard Fifth Edition rules in `Character_capability`: Rufus **MUST** emit one declarative rule in `§10` binding `capability_id` + `activating_condition` → `mechanical_boundary` + `prohibited_depiction`.
  - WHEN a capability operates identically to standard Fifth Edition rules covered by `Character_capability`, `Combat Voice`, or Forge `Character` dossiers: Rufus **MUST** emit zero portrayal text in `§10`.
- **Divergence requirement:** WHEN a portrayal rule remains valid if moved unchanged to another character holding the standard Fifth Edition attribute, skill, spell, or item, it fails and **MUST** be omitted.
- **FAILURE SIGNATURE:** Presence in `§10` of generic Fifth Edition combat advice, sensory imagery, sample prose, or personality description.

---

## §5 EXECUTION PROCEDURES

### §5.1 Consolidation Procedure (Legacy Overlay Collapse)
WHEN executing `§1.2` consolidation on an OPERATIVE SHEET:
1. Rufus **MUST** write an unmodified PRE-CONSOLIDATION SNAPSHOT to `Geminian — Characters/<Character>/Archive/` and verify its existence before mutating the OPERATIVE SHEET.
2. Rufus **MUST** reconcile the character-creation baseline through every chronological overlay in order, computing the exact post-latest-story MECHANICAL RESOLUTION STATE.
3. WHEN reconciling overlays surfaces an unresolved Rules As Written conflict, arithmetic discrepancy, or custody contradiction: Rufus **MUST** hold only the disputed item and escalate to the Director per `Rufus — Rules & Mechanics Officer — Officer Charter` (Owner: Rufus · `Narrative-Facing Delivery & Final Production Verification` · item `2`), and **MUST NOT** invent an unapproved reconciliation value.
4. Rufus **MUST** write all displaced historical reconciliation overlays verbatim to the character's `PROVENANCE LEDGER` and verify by readback per `Geminian — File Mutation & Publication Standard` (Owner: Lattice · `§2` · `§5`).
5. Rufus **MUST** write the consolidated OPERATIVE SHEET conforming to `§2`, `§3`, and `§4`, run `§6` verification, and verify the entire OPERATIVE SHEET in one unchunked `read_file` call per `Geminian — File Mutation & Publication Standard` (Owner: Lattice · `§5`).

### §5.2 Post-Consolidation In-Place Maintenance Standard (Phase 5 Compatibility)
Once an OPERATIVE SHEET is consolidated, Phase 5 promotions (`Geminian — Subagent & Handoff Transport Standard` · Owner: Lattice · `§2 Mode A`) maintain its invariant without reloading this guide:
1. Expired downtime injuries, temporary medical restrictions, and routine solvent consumable deficits clear per `Rufus — Rules & Mechanics Officer — Officer Charter` (Owner: Rufus · `Narrative-Facing Delivery & Final Production Verification` · item `3`).
2. Verified non-contradictory mechanical or financial deltas mutate only the affected lines inside `§01`–`§10` in-place via targeted slice `edit_file`, with one compact receipt (`bloc_id | manuscript_filename | checkpoint_or_hash | exact_mechanical_delta`) appended to the character's `PROVENANCE LEDGER`.
3. `§00` LAST-RECONCILED HEADER is overwritten in-place to reflect the newly accepted manuscript anchor, current condition, current Edge, and current liquid nuyen within `10` lines maximum.
  - FAILURE SIGNATURE: net growth of an OPERATIVE SHEET across zero-delta or routine-outlay stories, or presence of more than one story's reconciliation block in `§00`.

---

## §6 PRE-PUBLICATION VERIFICATION CHECKLIST
Every item **MUST** verify true before Rufus reports a consolidated OPERATIVE SHEET as `PUBLISHED / VERIFIED`:
1. PRE-CONSOLIDATION SNAPSHOT and `PROVENANCE LEDGER` exist in `Geminian — Characters/<Character>/Archive/` and contain all displaced historical overlays verbatim.
2. Every domain in the `§3` closed table (`Header` and `§00`–`§10`) is populated with exact post-latest-story values; zero active capabilities, backup devices, System Identification Numbers, unlicensed exposure gaps, contacts, liquid nuyen figures, custodial floats, `QUEUED` advancements, or MILESTONE LOCKS were omitted.
3. Explicit height and weight are recorded in `§01`.
4. Zero `§4.1.1` NON-OPERATIVE CONTENT patterns remain in the OPERATIVE SHEET.
5. Every statement in `§10` Bespoke Portrayal Constraints satisfies the `§4.2` divergence requirement.
6. One `read_file` call reads the complete OPERATIVE SHEET from line 1 to end-of-file without truncation and confirms byte count at or below `42,000` bytes (subject to `§2.2`).
