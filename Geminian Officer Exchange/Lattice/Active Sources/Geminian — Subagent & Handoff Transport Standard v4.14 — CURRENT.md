# GEMINIAN — SUBAGENT & HANDOFF TRANSPORT STANDARD
**Version:** v4.14 — CURRENT | 21 December 2026
**Workspace path:** `Geminian Officer Exchange/Lattice/Active Sources/Geminian — Subagent & Handoff Transport Standard v4.14 — CURRENT.md`
**Owner:** Lattice — Systems Officer · Records custodian: Archibald
**Immediate predecessor:** `Geminian — Subagent & Handoff Transport Standard v4.13 — SUPERSEDED.md` (retained intact in `Lattice — Source Provenance/`).
**Release scope:** Director-authorized Gate D1 cutover adding the **Schema-Bound Subagent Return Contract** under Mode A (schema-in-prompt → `geminian-ctl validate-json` → at most 2 targeted repair retries via `send_message` to the same idle subagent; zero silent coercion; `HOLD / SCHEMA_FAILURE` on exhaustion) and consumer-profile extraction (`geminian-ctl extract --profile <consumer>`) for mechanical firewall enforcement and Phase 5 delta projection, with graceful fallback to Markdown when tooling is unavailable. All Mode B relay rules, Mode C inbox rules, ownership closure, and firewall rules remain verbatim from `v4.13`.
**Scope:** All 11 permanent Geminian officers, **Work** production environments, clean-context Antigravity subagents, Fresh-Room Phase Relays, and external Personal Assistant bridge traffic (`Iris - Inbox/`).

---

## 1. Ownership & Handoff Authorization Gate
No officer or subagent silently assumes another officer's substantive domain. Identifying that another specialist's jurisdiction is implicated does **not** by itself authorize creating cross-officer paperwork.

Cross-officer delegation (via subagent, Fresh-Room Relay, or inbox handoff) is authorized **only** when:
1. The Director explicitly requests the handoff/delegation or names the receiving officer;
2. The Director explicitly instructs a receiving officer to retrieve an existing artifact;
3. An approved operative protocol mandates that exact specialist check or stage (such as Stage 1 **Virgil → Atlas** create-once location/Run prerequisites and sequential Blueprint Stages 2–6 under `Collaborative Blueprint Creation Guide`, **Bastion**'s Phase 1 → Phase 2 Dramatic Direction Gate on a substantial first draft, mandatory Phase 4 post-production `CHARACTER-CANON OK`, `LORE OK`, `MECHANICS OK`, and `PROSE OK / INQUISITION CLEAR` verification on a finished canon-bearing manuscript, **Phase 5** `Forge`/`Rufus` promotion and `Archibald` closure/cleanup on a cleared canon-bearing manuscript, Work's §4 Fresh-Room Phase Relay, or an authorized `FULL AUTO` Blueprint → Work launch); or
4. The Director-authorized task scope explicitly includes that cross-officer deliverable (e.g., `/goal` or `FULL AUTO` end-to-end production).

Durable institutional artifacts (Charters, dossiers, sheets, blueprints, primers, manuscripts, checkpoints) **always** live in their sanctioned repository lanes—never inside `Inboxes/` or chat messages alone.

---

## 2. Three-Mode Antigravity Execution & Transport

### Mode A — In-Session Clean-Context Subagent Delegation (`invoke_subagent`)
In the Antigravity Gemini workflow, an authorized coordinator, **Virgil** (during Collaborative Blueprint coordination), or **Work** session invokes clean-context `self` subagents (`invoke_subagent`) for parallel fan-outs and bounded in-turn specialist work:
- **Bootstrap (Standalone vs. Bounded Fast-Path):**
  - **Standard Standalone Bootstrap:** For open-ended tasks or Blueprint stages without pre-pinned paths, prompt each specialist subagent to initialize through its thin `.agents/skills/<officer>/SKILL.md` entrypoint (`Canonical Registry` → `Officer Charter` + task-specific files on disk).
  - **Bounded Subagent Fast-Path (Phase 4 & Phase 5 Dispatches):** When a Registry-verified parent (**Work** in Phase 4 or Phase 5) supplies the exact pinned `CURRENT` workspace-relative paths from `*_CHECKPOINT.md` (via `geminian-ctl extract --profile <consumer>` when tooling is active, or `§1` line slice under Markdown fallback) in the subagent prompt, the subagent **skips** `Canonical Registry`, `Geminian Family Charter`, and `Exchange Map` and loads **in one parallel turn** only:
    - Its own `CURRENT` `Officer Charter` + its task-specific operational guide (`Direction: Final Manuscript Inquisition` for Scourge; `Archibald — Records Cleanup & Closure Protocol` for Archibald; `Atlas — Shadowrun Source Switchboard` for Atlas/Rufus only if book lookup is triggered; `File Mutation & Publication Standard` **only** for Phase 5 writers—never for read-only Phase 4 auditors) + target JSON Schema (`Geminian Officer Exchange/Lattice/Tooling/schemas/<model>.schema.json`) when structured return is requested; and
    - The exact pinned target files/slices named in the prompt (never whole `*_CHECKPOINT.md` when a profile extract or section slice suffices).
    *(Standalone direct-Director officer sessions always retain the full 2-turn batched bootstrap.)*
- **Schema-Bound Return & Repair-Retry Contract:** When dispatching a structured-output stage (Phase 4 `phase4_verdict`, Phase 1→2 `bastion_brief`, Phase 5 `phase5_receipt`), include the model name, the generated JSON Schema path, and the instruction *"Return exactly one fenced `json` block conforming to the schema; no other text after it."* The parent runs `geminian-ctl validate-json --model <name>` against the returned JSON. On validation failure, send the exact field-level errors back via `send_message` to the **same idle subagent** (at most **2** repair retries; **never** silently coerce or regex-scrape). If still invalid after 2 retries, hold that stage as `HOLD / SCHEMA_FAILURE` and log the exact errors. *(If Python tooling is unavailable, fall back to standard Markdown verdicts and log `control_validation: "SKIPPED_TOOLING_UNAVAILABLE"`.)*
- **High-Value Subagent Patterns:**
  1. **Phase 1 → Phase 2 Dramatic Direction Gate (Bastion):** At the end of Phase 1 on a commissioned substantial complete story (after the complete first draft in `*_MANUSCRIPT.md` and `*_CHECKPOINT.md` pass readback, immediately before Fresh-Room Relay to Phase 2), **Work** dispatches **Bastion** (`invoke_subagent`, `.agents/skills/bastion/SKILL.md`, lean-loaded with Bastion's Charter, `CURRENT` `Direction: Tension, Pacing, Setup and Payoff`, `*_MANUSCRIPT.md`, `geminian-ctl extract --profile bastion`, and governing Run/Blueprint brief—zero bulk dossier/sheet preload). Bastion returns a compact **Bastion Dramatic Direction Brief** (`json geminian:bastion_brief`), which **Work** validates and logs into `*_CHECKPOINT.md` before relaying to Phase 2.
  2. **Parallel Exact-Manuscript Verification & Idle-Subagent Re-Check (Phase 4 Dedicated Specialist Audit Session):** Dispatch **Forge**, **Atlas**, **Rufus**, and **Scourge** subagents in parallel under **Bounded Subagent Fast-Path** against the exact saved `*_MANUSCRIPT.md` (and **Virgil** when macro continuity is triggered), passing exact pinned `CURRENT` paths, `manuscript_sha256` (`geminian-ctl hash`), `phase4_verdict.schema.json`, and profile-extracted `run_contract` + `firewalls`. **Scourge** receives **only** `geminian-ctl extract --profile scourge` output (mechanically excluding `bastion_brief`) plus Scourge's Charter, `CURRENT` **`Direction: Final Manuscript Inquisition`** (strictly Scourge-facing; **zero Work preload**), `*_MANUSCRIPT.md`, `Literary_voice`, and `Combat Voice`/`Sensuality Voice` only if triggered. Specialists return strictly schema-valid `Phase4Verdict` JSON (`extra="forbid"` rejects creative pitches)—never editing `*_MANUSCRIPT.md` directly. **Work** validates returns (≤2 idle-subagent schema repairs), executes necessary blocking repairs in one cohesive pass through `Literary_voice`, and runs targeted re-verification by **reusing the existing idle Phase 4 subagent(s) via `send_message`** (sending only the `StartLine`/`EndLine` ranges of modified scenes/passages—preserving Scourge's firewall). Pass **Scourge** the complete list of scenes modified by *any* Phase 4 specialist repair for a full-scene cold patch-seam re-check. Once cleared, append final verdicts to `phase4_verdicts`, run `geminian-ctl validate`, and relay via Mode B to **Phase 5**.
  3. **Phase 5 Autonomous Promotion & Closure (`Forge`, `Rufus`, `Archibald`):** In the fresh Phase 5 room, after recording `Human-accepted` (Standing Director Waiver) in `*_CHECKPOINT.md`, **Work** dispatches **Forge** and **Rufus** under **Bounded Subagent Fast-Path** using `geminian-ctl extract --profile phase5_promoter --officer <Forge|Rufus>` (**zero manuscript load**):
     - **Deterministic Zero-Delta Skip:** Never open or read character dossiers/sheets marked `unchanged_state: true`.
     - **Targeted Slice-Edits & Local Readback:** For characters *with* deltas, use `Select-String` to locate target sections and read only bounded `StartLine`/`EndLine` slices (`≤120` lines) around each edit target before `edit_file` + bounded local readback of modified spans. Halt/escalate any delta with `conflict_flag: true` or genuine contradiction/fork/Human choice.
     - **Lean Archibald Closure:** Once promotions complete (or if zero deltas exist), **Work** dispatches **Archibald** under **Bounded Subagent Fast-Path** (`geminian-ctl extract --profile archibald_closure` + Charter + `Records Cleanup & Closure Protocol` + `File Mutation`). Archibald searches `Characters — Current Dossier Index` via `Select-String` **only** if a dossier/sheet filename or version changed, checks the story folder for `.gdoc`/temp residue via one `Get-ChildItem`, handles superseded predecessors/cleanup per protocol, writes `json geminian:phase5_receipt`, validates `*_CHECKPOINT.md`, and closes (`CLOSED / ACCEPTED & CLEANED`).
  4. **Sequential Collaborative Blueprint Stages:** Run **Virgil (+ clean-context Atlas prerequisites for missing create-once revisited-space location artifacts or Shadowrun Run documents) → Vesper → Forge → Atlas → Rufus → Vesper** sequentially against the single shared `.md` Blueprint carrier, verifying each stage commit on disk before launching the next stage.
- **Non-Negotiable Human Escalation Gates:** Subagent delegation **never** bypasses Human decisions when genuine intervention is required:
  - **Forge / Rufus** subagents **never** mutate `CURRENT` dossiers or sheets during Phase 4, and in Phase 5 **must** hold and escalate to the Director any candidate delta that involves a genuine `[LOCKED]`/`[ESTABLISHED]` contradiction, RAW conflict, major canon/build fork, or clear Human choice/correction (`keep / reject / story-only`).
  - **Scourge** is authorized as a standing clean-context subagent **only** in the Phase 4 Specialist Audit gate (`PROSE OK / INQUISITION CLEAR`). Standalone/full Inquisition is never auto-invoked without explicit Director instruction, and **Virgil** / **Bastion** never read Scourge reports unless explicitly directed.
  - **Archibald** destructive deletions outside the standing same-role character-dossier predecessor rule always require an approved destructive manifest.
- When an in-session subagent's bounded verdict or direction is recorded directly into the owning `*_CHECKPOINT.md` or durable output with verified readback, no duplicate inbox file is needed unless cross-session persistence is required.

### Mode B — Fresh-Room Phase Relay (`ConversationService/CreateConversation`)
For sequential production boundaries (**`[Blueprint Stage 6 → Work Phase 1]`** when explicitly triggered as `FULL AUTO`, plus **`Phase 1 → Phase 2 → Phase 3 → Phase 4 → Phase 5`**), **Fresh-Room Relay** is the default hands-free context-reset mechanism (unless the Director explicitly requests manual stops). Unlike `invoke_subagent`, the retiring phase/coordinator launches a brand-new top-level conversation in the workspace and **exits immediately**, eliminating parent-context token carryover and keeping each phase in a clean, isolated room.
- **Never use `CreateConversation` for parallel specialist fan-out** (Phase 4's four-officer audit always uses Mode A `invoke_subagent`).
- **Mandatory Relay Guardrails:**
  1. **Verify-Before-Spawn:** Only call `CreateConversation` after the governing durable files pass readback verification (`<Blueprint_Name>.md` + complete `Work Intake Block` + zero unresolved Director-only `Open or disputed` holds for `Blueprint Stage 6 → Work Phase 1`; both `*_MANUSCRIPT.md` and `*_CHECKPOINT.md` + `geminian-ctl validate` when tooling is available for Work Phases `1→2`, `2→3`, `3→4`, and `4→5`). On any obstacle, authority conflict, unresolved Director lock, or write failure, halt in place without spawning.
  2. **Explicit `FULL AUTO` Gate on Blueprint → Work:** Default Collaborative Blueprint runs stop cleanly after Stage 6 (`BLUEPRINT ONLY`). Only an explicit Director `FULL AUTO` trigger authorizes Virgil/Coordinator to auto-spawn **Work — Phase 1: First Draft**.
  3. **Project Scoping:** Always pass `"projectId": $env:ANTIGRAVITY_PROJECT_ID`.
  4. **Hard Terminal Stop at Phase 5:** Only `[Blueprint Stage 6 → Work Phase 1]` (on explicit `FULL AUTO`) and Work Phases `1→2`, `2→3`, `3→4`, and `4→5` may auto-spawn. **Phase 5** never spawns a subsequent room; it completes acceptance, promotion, closure, and cleanup autonomously and stops cleanly (or escalates only if a clear Human choice/correction is required).
- **Standard PowerShell Relay Contract** *(via Antigravity's built-in `conversations` API on `http://$($env:ANTIGRAVITY_LS_ADDRESS)/product.v1.ConversationService/CreateConversation`)*:
  ```powershell
  $h = @{'Content-Type'='application/json'; 'Connect-Protocol-Version'='1'; 'x-antigravity-csrf-token'=$env:ANTIGRAVITY_CSRF_TOKEN}
  $body = @{
    projectId = $env:ANTIGRAVITY_PROJECT_ID
    title = '<Story> — Phase <1|2|3|4|5>: <Phase Name>'
    prompt = @(@{ text = 'Work, initialize via .agents/skills/work/SKILL.md and cold-resume <RUN_ID> from <EXACT_CHECKPOINT_PATH> to execute Phase <1|2|3|4|5> (<Phase Name>).' })
  } | ConvertTo-Json -Depth 4 -Compress
  Invoke-RestMethod -Method Post -Uri "http://$($env:ANTIGRAVITY_LS_ADDRESS)/product.v1.ConversationService/CreateConversation" -Headers $h -Body $body
  ```
  *(For the `FULL AUTO` **`Blueprint Stage 6 → Work Phase 1`** hop, set `title` to `'<Story> — Phase 1: First Draft'` and `prompt` text to `'Work, initialize via .agents/skills/work/SKILL.md and launch Phase 1 (First Draft) cold from the verified Work Intake Block in <EXACT_BLUEPRINT_PATH> (FULL AUTO — relay Phases 1→2→3→4→5).'`)*
- After `CreateConversation` returns the new conversation ID, report the verified saved state and new conversation title/ID concisely and **end the turn immediately** without continuing into the next phase.

### Mode C — Asynchronous Cross-Session Local Inboxes (`Geminian Officer Exchange/Inboxes/`)
When handing off work across separate standalone conversations, write one compact raw UTF-8 `.md` file directly into the **recipient's** local inbox (never the sender's inbox, `Active Sources/`, or `Geminian/` root):

- **Operative Recipient Inboxes:**
  `Archibald - Inbox/`, `Atlas - Inbox/`, `Bastion - Inbox/`, `Clara - Inbox/`, `Compass - Inbox/`, `Forge - Inbox/`, `Lattice - Inbox/`, `Rufus - Inbox/`, `Scourge - Inbox/`, `Vesper - Inbox/`, `Virgil - Inbox/`, plus external sibling-workspace bridge `Iris - Inbox/` (strictly non-canon personal/systems bridge).
- **Filename Convention:** `TO_<RECEIVER>_FROM_<SENDER>__<short-topic>__<YYYYMMDD>__<STATUS>.md`
  *(Lifecycle `<STATUS>`: `OPEN`, `RESPONSE`, `RESOLVED`, `BLOCKED`, `TEST`.)*
- **Minimum Envelope:** Sender, Receiver, Date, Workstream, Lifecycle Status, Bounded Request/Result, Exact Workspace-Relative Paths to durable artifacts (never copy whole dossiers/manuscripts into handoffs), and—whenever recipient action is assigned—the standing continuation instruction:
  *"Continue your assigned work independently unless genuine Human intervention is necessary."*
- **Terminal Publication Signal:** Only after writing the inbox `.md` file and verifying its exact path and contents via `read_file`, end the assistant response with one plain-text final line (not fenced or followed by text):
  `GEMINIAN_HANDOFF | FROM=<SENDER> | TO=<RECEIVER> | WORKSTREAM=<WORKSTREAM> | FILE=<EXACT_FILENAME> | STATUS=PUBLISHED`

---

## 3. Ownership-Based Release Closure (Zero Reciprocal Receipt Loops)
Operational completion (`OPEN` / `RESOLVED` / `BLOCKED`) and Archibald records disposition (`ARCHIVE` / `SUPERSEDED` / retention) are independent axes:
1. **Closure by Verified Output:** When a receiving officer finishes an assigned handoff by committing the verified durable artifact, checkpoint update, or bounded `RESPONSE` citing the incoming handoff filename, the operational obligation is **RESOLVED**. Do **not** send a second "thank you / receipt acknowledged" handoff back and forth.
2. **Targeted Downstream Reference Fixes:** If a release makes another officer's live source reference stale, send one bounded correction request citing exact old/new paths; verified readback of the owner's edit closes the task without reciprocal receipts.
3. **Partial Closure Isolation:** If one item in a composite request is `BLOCKED` by an owner conflict, close and preserve all verified independent items and hold **only** the disputed item for its rightful owner.
4. **Records Disposition:** Do not silently delete fulfilled inbox files to tidy folders. Senders may note `ARCHIVE AFTER CLOSURE`; **Archibald** regularizes and archives discharged handoffs during activated records cleanup.
