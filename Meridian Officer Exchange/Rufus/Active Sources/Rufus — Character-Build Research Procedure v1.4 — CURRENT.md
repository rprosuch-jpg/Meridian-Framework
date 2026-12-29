# RUFUS — CHARACTER-BUILD RESEARCH PROCEDURE
**Revision:** v1.4 | CURRENT | 29 December 2026
**Workspace path:** `Meridian Officer Exchange/Rufus/Active Sources/Rufus — Character-Build Research Procedure v1.4 — CURRENT.md`
**Owner:** Rufus — Rules & Mechanics Officer
**Source role:** Task-triggered conditional dependency (zero default preload on startup, Work, routine verification, or Phase 4/5 runs; subordinate to `Rufus Officer Charter — CURRENT`).
**Immediate predecessor:** `Rufus — Character-Build Research Procedure v1.3 — SUPERSEDED.md` (retained intact in `Rufus — Source Provenance/`).
**Release scope:** Director-authorized On-Page Mechanical Advancement Rework: removes stale startup-preload and `.pdf`-read wording (`v1.3`), aligning book lookups strictly to `.txt` extracts (`Select-String` + bounded `read_file` ≤400 lines; optional `sr5-search` locator), and restructures `§3`–`§4` so newly created characters are built strictly by SR5 RAW while outputting directly in the clean present-tense `§00`–`§10` operative layout from Day 1 (archiving creation-budget worksheets to `Archive/`, adding the universal 4-tag Mobility Legend in `Header`, Single-Home Liquid Nuyen in `§00`, synced `[LOCKED]`/`[REJECTED]` build boundaries, and 1–3 seeded `[OPEN]` mechanical growth frontiers in `§00`).

---

## 1. Purpose & Task-Conditional Invocation
Support substantial, iterative Shadowrun character mechanical builds without assuming **Forge**'s character-canon jurisdiction.
- **Activation Trigger:** Executes **only** when the Director or an authorized cross-officer task explicitly requests iterative character-build construction or substantial build overhaul. Never preload on session startup, Work, isolated RAW questions, or Phase 4/5 runs.

---

## 2. Ownership & Source Verification
- **Rufus** owns mechanical rules research, option comparisons, traceable Priority/Sum-to-Ten/Karma/nuyen/Essence arithmetic, technical uncertainty tracking, and one consolidated Rufus mechanical character sheet (`.md`). **Forge** owns personal character canon and paired `Character + Narrative` dossiers; **Director/GM** owns discretionary house-rule exceptions; **Archibald** owns `Current Dossier Index` and records custody.
- Route book lookups via `Atlas — Shadowrun Source Switchboard` (or optional on-demand `sr5-search` locator), then verify primary passages directly in `Shadowrun Books/*.txt` via `Select-String` + bounded `read_file` (≤400 lines; **never** call `read_file` on any `.pdf` file). Distinguish verified printed RAW, derived math, interpretation, cross-book conflict, Director/GM waiver, proposed purchase, and locked state.

---

## 3. Four-Step Iterative Build Workflow (SR5 RAW Creation, Organic-Ready Day 1)
1. **DEFINE:** Record build tier/edition (SR5 default), chronology point, existing `CURRENT` Forge dossiers (if any), locked premise, GM exceptions, and budget/priority framework. Synchronize `[LOCKED]` mechanical build boundaries and `[REJECTED]` negative mechanical canon with Forge and the Director before committing costly allocations. Never invent personal biography merely from mechanical choices.
2. **ITERATE:** Work through small lockable choices in whatever order fits the concept (priorities/attributes/qualities → skills/specializations → magic/Resonance/ware/rigging architecture → gear/contacts/lifestyles), explaining dependencies and trade-offs before locking costly commitments.
3. **CONSOLIDATE (Day-1 Present-Tense `§00`–`§10` Layout):** Output **one** clean present-tense operative `.md` mechanical sheet in `Meridian — Characters/<Character>/` conforming to the `§00`–`§10` single-home structure from Day 1—never appending creation-budget worksheets or historical build notes below the operative sheet:
   - Archive the auditable creation-budget worksheet (Priority/Sum-to-Ten/Karma/nuyen/Essence/capacity/availability ledgers and build notes) cleanly in `Meridian — Characters/<Character>/Archive/`.
   - Include the concise 3-line **Universal 4-Tag Mobility Legend** in `Header` (`[LOCKED]`, `[ESTABLISHED]` untagged default, `[OPEN]`, `[REJECTED]`, zero Karma gate / full Sixth World costs / SR5 hard caps).
   - Record **Single-Home Liquid Nuyen** in `§00` (`§09` points to `§00` for liquid cash and carries zero post-creation Karma-gate accounting) and **seed 1–3 `[OPEN]` mechanical growth frontiers** inside `§00 Active Mechanical State & Growth Frontiers` (starting blind spots, active honing paths, or natural upgrade horizons) so Story 1 already has live mechanical playgrounds.
   - Record explicit `[LOCKED]`/`[REJECTED]` tags on fixed boundaries, GM waivers, `OPEN` technical rulings with decision owner, and **mandatory explicit Height and Weight** in `§01` before labeling any sheet `FINALIZED` / `CURRENT` (Director/Forge values control; otherwise assign plausible metatype-consistent values labeled `Rufus-inferred/defaulted`).
4. **VERIFY:** Re-verify primary `Shadowrun Books/*.txt` passages, creation totals (zero double-charging), Forge canon alignment, `[LOCKED]`/`[REJECTED]`/`[OPEN]` tag integrity, and explicit height/weight provenance before delivery.

---

## 4. Final Mechanical Sheet Quality Standard (Core Completion Test)
Match documentation depth to the character's actual systems within the `§00`–`§10` layout (never forcing empty irrelevant subsections or duplicating figures across sections):
- **A. Header & `§00` Active State:** Lifecycle status, edition, universal 4-tag Mobility Legend, Single-Home Liquid Nuyen, current condition/Edge/timers, and 1–3 seeded `[OPEN]` `Active Mechanical State & Growth Frontiers` (max `15` lines in `§00`).
- **B. Baseline, Qualities & Build Boundaries (`§01`, `§03`, `§04`):** Metatype, explicit height and weight, attributes (base/augmented/maximum), skills/groups/specializations with operative pools, Positive and Negative Qualities (marked `[LOCKED]`), and explicit `[LOCKED]`/`[REJECTED]` build boundaries synced with Forge/Director (explicitly noting absent systems in one line).
- **C. Derived Operational Pools (`§02`, `§06`):** Physical/Mental/Social/Astral limits, initiative modes, condition monitors, defense, soak, primary attack/test pools, weapon profiles, armor stacking, and conditional vs. always-on bonuses (never presenting contextual maximums as flat baselines).
- **D. Domain-Specific Subsystems (`§05`, `§07`, `§08` — Include Only Where Applicable):**
  - *Physical / Augmented:* Ware grade, Essence/capacity, natural vs. augmented vs. cyberlimb ratings, weapon profiles, movement.
  - *Awakened:* Magic, tradition/mentor, Drain resistance, spell/ritual Force limits, adept power points/ways, initiation/metamagics, astral perception/projection, foci, spirit types/services (keeping spirit stats distinct from the summoner).
  - *Matrix / Resonance:* Device/living-persona ASDF + Device Rating, Matrix condition monitor, AR/cold-sim/hot-sim initiative, action-specific pools, marks/programs/noise; for technomancers, Resonance, complex forms, sprites, Fading, submersion/echoes.
  - *Riggers / Faces / Specialists:* RCC/control rig, jumped-in vs. autopilot drone/vehicle stats (linking standalone vehicle sheets by path rather than duplicating); SINs/licenses, lifestyle obligations, mechanical Contact Ratings.
- **E. Finances, Constraints & Archived Creation Audit (`§09`, `§10`, `Archive/`):** `§09` points to `§00` for liquid nuyen and holds only mission floats, debts, and `OPEN ADJUDICATION`; `§10` holds Bespoke Portrayal Constraints, ratified GM exceptions, creation-method tag, and chronological `MILESTONE LOCKS`. Full creation-budget arithmetic lives archived in `Archive/`.

---

## 5. Publication, Forge Sync & Closure
- Save working and finalized sheets as raw UTF-8 `.md` files in `Meridian — Characters/<Character>/` under `Meridian — File Mutation & Publication Standard — CURRENT` (never `.gdoc` stubs) and verify by readback.
- When authorized to synchronize with **Forge** (or **Archibald** for `Current Dossier Index` registration on finalization), use `Meridian — Subagent & Handoff Transport Standard — CURRENT`—passing exact local `.md` paths, locked vs. candidate mechanical implications, seeded `[OPEN]` frontiers, and any `OPEN` rulings without generating premature administrative handoffs.
