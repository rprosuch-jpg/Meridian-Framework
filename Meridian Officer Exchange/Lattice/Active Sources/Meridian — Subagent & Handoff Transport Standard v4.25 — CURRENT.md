# MERIDIAN — SUBAGENT & HANDOFF TRANSPORT STANDARD
**Version:** v4.25 — CURRENT | 30 December 2026
**Workspace path:** `Meridian Officer Exchange/Lattice/Active Sources/Meridian — Subagent & Handoff Transport Standard v4.25 — CURRENT.md`
**Owner:** Lattice — Systems Officer · Records custodian: Archibald
**Immediate predecessor:** `Meridian — Subagent & Handoff Transport Standard v4.24 — SUPERSEDED.md` (retained intact in `Lattice — Source Provenance/`).
**Release scope:** Replaces the verbatim four-item delegation authorization list in `§1` with a single-home pointer to `Meridian Family Charter — CURRENT` (`Antigravity Delegation & Handoff Rule`, per `File Mutation Standard §2.7`).
**Scope:** All 11 permanent Meridian officers, **Work** production environments, clean-context Antigravity subagents, Fresh-Room Phase Relays, and external Personal Assistant bridge traffic (`Iris - Inbox/`).

---

## 1. Ownership & Handoff Authorization Gate
No officer or subagent silently assumes another officer's substantive domain, and identifying that another specialist's jurisdiction is implicated does not authorize creating cross-officer paperwork. Cross-officer delegation (via subagent, Fresh-Room Relay, or inbox handoff) is authorized strictly under `Meridian Family Charter — CURRENT` (`Antigravity Delegation & Handoff Rule`).

Durable institutional artifacts (Charters, dossiers, sheets, blueprints, primers, manuscripts, checkpoints) **always** live in their sanctioned repository lanes—never inside `Inboxes/` or chat messages alone.

---

## 2. Three-Mode Antigravity Execution & Transport

### Mode A — In-Session Clean-Context Subagent Delegation (`invoke_subagent`)
An authorized coordinator, **Virgil** (during Collaborative Blueprint coordination), or **Work** session invokes clean-context `self` subagents (`invoke_subagent`) for parallel fan-outs and bounded in-turn specialist work:

- **Bootstrap (Standalone vs. Bounded Fast-Path):**
  - **Standard Standalone Bootstrap:** For open-ended tasks or Blueprint stages without pre-pinned paths, prompt each specialist subagent to initialize through its thin `.agents/skills/<officer>/SKILL.md` entrypoint (`Canonical Registry` → `Officer Charter` + task-specific files on disk).
  - **Bounded Subagent Fast-Path (Phase 4 & Phase 5 Dispatches):** When a Registry-verified parent (**Work**) supplies exact pinned `CURRENT` paths from `*_CHECKPOINT.md` (via `meridian-ctl extract --profile <consumer>` when tooling is active, or `§1` slice under Markdown fallback), the subagent **skips** `Canonical Registry`, `Meridian Family Charter`, and `Exchange Map`, loading **in one parallel turn** only:
    - Own `CURRENT` `Officer Charter` + task-specific operational guide (`Direction: Final Manuscript Inquisition` for Scourge; `Records Cleanup & Closure Protocol` for Archibald; `Atlas — Shadowrun Source Switchboard` for Atlas/Rufus only if book lookup is triggered; `File Mutation & Publication Standard` **only** for Phase 5 writers—never for read-only Phase 4 auditors) + target JSON Schema (`Meridian Officer Exchange/Lattice/Tooling/schemas/<model>.schema.json`) when structured return is requested; and
    - The exact pinned target files/slices named in the prompt (never whole `*_CHECKPOINT.md` when a profile extract suffices).
    *(Standalone direct-Director officer sessions always retain the full 2-turn batched bootstrap.)*

- **Schema-Bound Return & Repair-Retry Contract:** When dispatching a structured-output stage (`bastion_brief`, `phase4_verdict`, `phase5_receipt`), include the model name, the generated JSON Schema path, and *"Return exactly one fenced `json` block conforming to the schema; no other text after it."* The parent runs `meridian-ctl validate-json --model <name>` against the return. On validation failure, send the exact field-level errors back via `send_message` to the **same idle subagent** (at most **2** repair retries; **never** silently coerce or regex-scrape). If still invalid after 2 retries, hold that stage as `HOLD / SCHEMA_FAILURE` and log the exact errors. *(If Python tooling is unavailable, fall back to plain Markdown verdicts and log `control_validation: "SKIPPED_TOOLING_UNAVAILABLE"`.)*

- **Idle-Subagent Selective Reuse (`send_message`):** When a post-repair or follow-up check applies to an existing subagent, reuse the idle subagent via `send_message` passing only modified `StartLine`/`EndLine` ranges (preserving any consumer-profile firewall) rather than spawning a fresh duplicate subagent or waking unaffected domains.

- **Standing Subagent Dispatch Patterns** *(substantive stage rules, delta contracts, firewalls, and escalation logic live in `Universal Work Execution Protocol` and `Collaborative Blueprint Creation Guide`)*:
  1. **Phase 1 → Phase 2 Dramatic Direction Gate (Bastion):** Single clean-context `self` subagent returning `json meridian:bastion_brief` via `meridian-ctl extract --profile bastion`.
  2. **Phase 4 Parallel Specialist Audit (`Forge`, `Atlas`, `Rufus`, `Scourge`, + `Virgil` if triggered):** Parallel `invoke_subagent` fan-out under Bounded Fast-Path supplying exact pinned paths, `manuscript_sha256`, `schemas/phase4_verdict.schema.json`, and consumer-profile extracts (`--profile scourge` mechanically excludes `bastion_brief`). Follow up on blocking repairs via selective `send_message` reuse.
  3. **Phase 5 Promotion & Lean Closure (`Forge`, `Rufus`, conditional `Atlas`, then `Archibald`):** Bounded Fast-Path dispatches using `meridian-ctl extract --profile phase5_promoter --officer <Officer>` (zero manuscript load; skip any officer with zero actionable unheld deltas) followed by `meridian-ctl extract --profile archibald_closure` returning `json meridian:phase5_receipt`.
  4. **Sequential Collaborative Blueprint Stages:** Sequential clean-context `invoke_subagent` stages (`Virgil [+ Atlas prerequisites] → Vesper → Forge → Atlas → Rufus → Vesper`) against the single shared `.md` Blueprint carrier, verifying disk readback before launching the next stage.

- **Non-Negotiable Human Escalation Gates:** Subagent delegation **never** bypasses protected Human decisions (`[LOCKED]`/`[ESTABLISHED]` canon contradictions, RAW conflicts, coupled sibling holds, major canon/build forks, protected Director world gates, unauthorized destructive deletions, or explicit Human choice/correction). Standalone Scourge Inquisition is never auto-invoked without explicit Director instruction, and Virgil/Bastion never read Scourge reports unless explicitly directed.
- When an in-session subagent's bounded verdict or direction is recorded directly into `*_CHECKPOINT.md` or durable output with verified readback, no duplicate inbox file is needed unless cross-session persistence is required.

### Mode B — Fresh-Room Phase Relay (`ConversationService/CreateConversation`)
For sequential production boundaries (**`[Blueprint Stage 6 → Work Phase 1]`** when explicitly triggered as `FULL AUTO`, **`Phase 1 → Phase 2 → Phase 3 → Phase 4 → Phase 5`**, Mode B Editorial Surgery stages, and optional **`Phase 5 → Virgil`** when an explicit finite `Batch queue` is active), **Fresh-Room Relay** is the default hands-free context-reset mechanism (unless the Director requests manual stops). The retiring room spawns a brand-new top-level conversation and **exits immediately**, eliminating parent-context token carryover.
- **Never use `CreateConversation` for parallel specialist fan-out** (Phase 4's four-officer audit always uses Mode A `invoke_subagent`).
- **Mandatory Relay Guardrails:**
  1. **Verify-Before-Spawn:** Call `CreateConversation` only after governing durable files pass readback verification (and `meridian-ctl validate` exits `0` when tooling is active; zero unresolved Director holds). Halt in place on any obstacle or write failure without spawning.
  2. **Explicit `FULL AUTO` Gate on Blueprint → Work:** Default Collaborative Blueprint runs stop after Stage 6 (`BLUEPRINT ONLY`). Only an explicit Director `FULL AUTO` trigger authorizes auto-spawning **Work — Phase 1: First Draft**.
  3. **Explicit Verified Gemini Neon Model Pinning, Project Scoping & Run Tagging:** Always pass `"projectId": $env:ANTIGRAVITY_PROJECT_ID`, `"model": "<PINNED_MODEL_ID>"`, and `"tags": @("meridian-phase", "run:<RUN_ID>")` on every spawned Work phase room (and `"model"` on `Phase 5 → Virgil` batch relays). Default `"model"` to **`"gemini-4-neon-high"`** (closed verified Gemini Neon enum: `"gemini-4-neon-low"`, `"gemini-4-neon-medium"`, `"gemini-4-neon-high"`, `"gemini-4-neon-xhigh"`) unless the Director explicitly pins another exact model ID. **Never omit `"model"`** (`ConversationService` silently defaults to `"flash"`) and **never use `"flash"` / `"pro"` tier aliases**. On `FULL AUTO` `Blueprint Stage 6 → Work Phase 1`, mint `<RUN_ID>` from the `Work Intake Block` identifier and pass it verbatim so Phases `1–5` share one `run:<RUN_ID>` tag.
  4. **Guarded Retiring-Room Self-Archive (Work Phases `1–4` & Auto-Spawned Batch Virgil Rooms):** Confirm `$created.conversation.id` is non-empty before calling `UpdateConversation` (`annotations.archived: true` on `$env:ANTIGRAVITY_CONVERSATION_ID`). If `UpdateConversation` fails, retry **only** `UpdateConversation`—never replay `CreateConversation`. Never delete a room mid-run, and never archive or delete the Director-initiated starting chat.
  5. **Hard Terminal Stop, Optional Batch Queue Relay & Clean-Close Self-Deletion at Phase 5:** When `Batch queue` in `*_CHECKPOINT.md` `§1` is absent or `NONE`, **Phase 5** never spawns a subsequent room. Strictly **after** `*_CHECKPOINT.md` is readback-verified as `CLOSED / ACCEPTED & CLEANED` (with `phase5_receipt` written, `meridian-ctl validate` passing when active, and **zero** holds or escalations):
     - **If `Batch queue` is non-empty:** Pop the head Bloc (`<NEXT_BLOC>`), form `<REMAINING_QUEUE>` (or `NONE`), and spawn a fresh downstream **Virgil** `FULL AUTO` room carrying `Batch queue: <REMAINING_QUEUE>`. Never loop beyond an explicit finite Director-declared list.
     - **Terminal Room Sweep & Self-Deletion:** Query `ListConversations` (`projectId`, `tags: ["meridian-phase", "run:<RUN_ID>"]`, `includeArchived: true`), delete every matching prior phase room (`id -ne $env:ANTIGRAVITY_CONVERSATION_ID`), and finally delete `$env:ANTIGRAVITY_CONVERSATION_ID` (falling back to `UpdateConversation` with `annotations.archived: true` if active-turn self-deletion is rejected).
     - **Abort Rule:** On any `HOLD`, schema failure, contradiction, Director escalation, or explicit Director request to retain transcripts, **halt any active `Batch queue` immediately** without spawning `<NEXT_BLOC>` and skip all conversation deletion.

- **Standard PowerShell Relay Contract** *(via Antigravity's built-in `conversations` API on `http://$($env:ANTIGRAVITY_LS_ADDRESS)/product.v1.ConversationService/<Method>`)*:
  ```powershell
  $h = @{'Content-Type'='application/json'; 'Connect-Protocol-Version'='1'; 'x-antigravity-csrf-token'=$env:ANTIGRAVITY_CSRF_TOKEN}
  $body = @{
    projectId = $env:ANTIGRAVITY_PROJECT_ID
    title = '<Story> — Phase <1|2|3|4|5>: <Phase Name>'
    model = 'gemini-4-neon-high' # closed Neon enum: gemini-4-neon-{low|medium|high|xhigh}; never omit or use flash/pro aliases
    tags = @('meridian-phase', 'run:<RUN_ID>')
    prompt = @(@{ text = 'Work, initialize via .agents/skills/work/SKILL.md and cold-resume <RUN_ID> from <EXACT_CHECKPOINT_PATH> to execute Phase <1|2|3|4|5> (<Phase Name>).' })
  } | ConvertTo-Json -Depth 4 -Compress
  $created = Invoke-RestMethod -Method Post -Uri "http://$($env:ANTIGRAVITY_LS_ADDRESS)/product.v1.ConversationService/CreateConversation" -Headers $h -Body $body
  $nextId = $created.conversation.id
  if (-not $nextId) { throw 'CreateConversation returned no conversation ID; aborting self-archive.' }
  # Work Phases 1–4 (and auto-spawned downstream batch Virgil rooms): self-archive retiring room ONLY after $nextId is verified (on archive failure, retry UpdateConversation alone)
  $arch = @{ conversationId = $env:ANTIGRAVITY_CONVERSATION_ID; annotations = @{ archived = $true } } | ConvertTo-Json -Depth 4 -Compress
  Invoke-RestMethod -Method Post -Uri "http://$($env:ANTIGRAVITY_LS_ADDRESS)/product.v1.ConversationService/UpdateConversation" -Headers $h -Body $arch | Out-Null
  ```
  *(For `FULL AUTO` **`Blueprint Stage 6 → Work Phase 1`**, set `title` to `'<Story> — Phase 1: First Draft'`, `tags` to `@('meridian-phase', 'run:<RUN_ID>')`, `prompt` text to `'Work, initialize via .agents/skills/work/SKILL.md and launch Phase 1 (First Draft) cold as <RUN_ID> from the verified Work Intake Block in <EXACT_BLUEPRINT_PATH> (FULL AUTO — relay Phases 1→2→3→4→5; Batch queue: <REMAINING_QUEUE_OR_NONE>).'`, omitting self-archive on a Director-initiated Blueprint chat while executing it on any auto-spawned downstream batch Virgil room.)*

- **Optional Batch Queue Relay (`Phase 5 → Virgil`) & Terminal Sweep Contract** *(strictly after verified `CLOSED / ACCEPTED & CLEANED` with zero holds/escalations)*:
  ```powershell
  $h = @{'Content-Type'='application/json'; 'Connect-Protocol-Version'='1'; 'x-antigravity-csrf-token'=$env:ANTIGRAVITY_CSRF_TOKEN}
  # Optional: only when Batch queue in *_CHECKPOINT.md §1 is non-empty (pop head <NEXT_BLOC>, pass shortened <REMAINING_QUEUE_OR_NONE>)
  $nextBody = @{
    projectId = $env:ANTIGRAVITY_PROJECT_ID
    title = '<NEXT_BLOC> — Blueprint (FULL AUTO)'
    model = 'gemini-4-neon-high' # closed Neon enum: gemini-4-neon-{low|medium|high|xhigh}
    prompt = @(@{ text = 'Virgil, initialize via .agents/skills/virgil/SKILL.md and run <NEXT_BLOC> in FULL AUTO Collaborative Blueprint mode (auto-spawned batch relay — self-archive upon relaying Stage 6 to Work Phase 1; Batch queue: <REMAINING_QUEUE_OR_NONE>).' })
  } | ConvertTo-Json -Depth 4 -Compress
  Invoke-RestMethod -Method Post -Uri "http://$($env:ANTIGRAVITY_LS_ADDRESS)/product.v1.ConversationService/CreateConversation" -Headers $h -Body $nextBody | Out-Null
  # Terminal Room Sweep & Self-Deletion for the completed <RUN_ID>
  $listBody = @{ projectId = $env:ANTIGRAVITY_PROJECT_ID; tags = @('meridian-phase', 'run:<RUN_ID>'); includeArchived = $true; pageSize = 100 } | ConvertTo-Json -Depth 4 -Compress
  $res = Invoke-RestMethod -Method Post -Uri "http://$($env:ANTIGRAVITY_LS_ADDRESS)/product.v1.ConversationService/ListConversations" -Headers $h -Body $listBody
  foreach ($c in $res.conversations) {
    if ($c.id -and $c.id -ne $env:ANTIGRAVITY_CONVERSATION_ID) {
      $del = @{ conversationId = $c.id } | ConvertTo-Json -Compress
      Invoke-RestMethod -Method Post -Uri "http://$($env:ANTIGRAVITY_LS_ADDRESS)/product.v1.ConversationService/DeleteConversation" -Headers $h -Body $del | Out-Null
    }
  }
  try {
    $selfDel = @{ conversationId = $env:ANTIGRAVITY_CONVERSATION_ID } | ConvertTo-Json -Compress
    Invoke-RestMethod -Method Post -Uri "http://$($env:ANTIGRAVITY_LS_ADDRESS)/product.v1.ConversationService/DeleteConversation" -Headers $h -Body $selfDel | Out-Null
  } catch {
    $selfArch = @{ conversationId = $env:ANTIGRAVITY_CONVERSATION_ID; annotations = @{ archived = $true } } | ConvertTo-Json -Depth 4 -Compress
    Invoke-RestMethod -Method Post -Uri "http://$($env:ANTIGRAVITY_LS_ADDRESS)/product.v1.ConversationService/UpdateConversation" -Headers $h -Body $selfArch | Out-Null
  }
  ```
- After `CreateConversation` returns the new conversation ID (Phases `1–4` or `FULL AUTO` Blueprint), report the verified saved state and new conversation title/ID concisely and **end the turn immediately**.

### Mode C — Asynchronous Cross-Session Local Inboxes (`Meridian Officer Exchange/Inboxes/`)
When handing off work across separate standalone conversations, write one compact raw UTF-8 `.md` file directly into the **recipient's** local inbox (never the sender's inbox, `Active Sources/`, or `Meridian/` root):

- **Operative Recipient Inboxes:** `Archibald - Inbox/`, `Atlas - Inbox/`, `Bastion - Inbox/`, `Clara - Inbox/`, `Compass - Inbox/`, `Forge - Inbox/`, `Lattice - Inbox/`, `Rufus - Inbox/`, `Scourge - Inbox/`, `Vesper - Inbox/`, `Virgil - Inbox/`, plus external sibling-workspace bridge `Iris - Inbox/` (strictly non-canon personal/systems bridge).
- **Filename Convention:** `TO_<RECEIVER>_FROM_<SENDER>__<short-topic>__<YYYYMMDD>__<STATUS>.md` *(Lifecycle `<STATUS>`: `OPEN`, `RESPONSE`, `RESOLVED`, `BLOCKED`, `TEST`.)*
- **Minimum Envelope:** Sender, Receiver, Date, Workstream, Lifecycle Status, Bounded Request/Result, Exact Workspace-Relative Paths to durable artifacts (never copy whole dossiers/manuscripts into handoffs), and—whenever recipient action is assigned—the standing continuation instruction: *"Continue your assigned work independently unless genuine Human intervention is necessary."*
- **Terminal Publication Signal:** Only after writing the inbox `.md` file and verifying its exact path and contents via `read_file`, end the assistant response with one plain-text final line (not fenced or followed by text):
  `MERIDIAN_HANDOFF | FROM=<SENDER> | TO=<RECEIVER> | WORKSTREAM=<WORKSTREAM> | FILE=<EXACT_FILENAME> | STATUS=PUBLISHED`

---

## 3. Ownership-Based Release Closure (Zero Reciprocal Receipt Loops)
Operational completion (`OPEN` / `RESOLVED` / `BLOCKED`) and Archibald records disposition (`ARCHIVE` / `SUPERSEDED` / retention) are independent axes:
1. **Closure by Verified Output:** When a receiving officer finishes an assigned handoff by committing the verified durable artifact, checkpoint update, or bounded `RESPONSE` citing the incoming handoff filename, the operational obligation is **RESOLVED**. Do **not** send a second "thank you / receipt acknowledged" handoff back and forth.
2. **Targeted Downstream Reference Fixes:** If a release makes another officer's live source reference stale, send one bounded correction request citing exact old/new paths; verified readback of the owner's edit closes the task without reciprocal receipts.
3. **Partial Closure Isolation:** If one item in a composite request is `BLOCKED` by an owner conflict, close and preserve all verified independent items and hold **only** the disputed item for its rightful owner.
4. **Records Disposition:** Do not silently delete fulfilled inbox files to tidy folders. Senders may note `ARCHIVE AFTER CLOSURE`; **Archibald** regularizes and archives discharged handoffs during activated records cleanup.
