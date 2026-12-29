# MERIDIAN — FILE MUTATION & PUBLICATION STANDARD
**Version:** v3.7 — CURRENT | 30 December 2026
**Workspace path:** `Meridian Officer Exchange/Lattice/Active Sources/Meridian — File Mutation & Publication Standard v3.7 — CURRENT.md`
**Owner:** Lattice — Systems Officer · Records custodian: Archibald
**Immediate predecessor:** `Meridian — File Mutation & Publication Standard v3.6 — SUPERSEDED.md` (retained intact in `Lattice — Source Provenance/`).
**Release scope:** Adds `§2.7` (**Single-Home Authority & Commit Routing**) and a pre-write single-home gate in `§2.3`, establishing default change-type commit routing, schema/code-beats-prose discipline, and pointer-only cross-axis edits.
**Scope:** Mandatory operational write, edit, publication, and recovery standard for all permanent Meridian officers, clean-context subagents, and Work production sessions across both Antigravity local workspaces and Web/Mobile Gemini cloud sessions.

---

## 1. Purpose & Core Model
Keep repository writes minimal, atomic, non-destructive, single-home, and verifiable across sessions without relying on chat memory.

`RESOLVE DESTINATION & SOLE HOME → MINIMIZE MUTATIONS → EXECUTE WRITE / UPLOAD → VERIFY BY READBACK → ARCHIVE PREDECESSOR & UPDATE REGISTRY LAST`

This standard governs file execution mechanics and commit routing only; it never transfers substantive specialist ownership, canon approval, or Archibald destructive-deletion authority.

---

## 2. Mandatory Meridian Publication Controls

1. **Destination Before Write (No Root Fallback).** Resolve the exact authorized writable directory from `Canonical Registry`, `Exchange Map`, or explicit Director instruction before writing. Neither `Meridian/` repository root (apart from root `GEMINI.md` and the non-authoritative `.meridian_runtime/` local tooling runtime lane), officer `Inboxes/` (for durable artifacts), Antigravity `brain/<conversation-id>/` session artifacts, nor external OS folders (`Desktop`, `Temp`) are implicit fallbacks for durable Meridian files. If a destination is genuinely ambiguous, **HOLD** only the affected write, preserve unaffected work, and ask the Director concisely where to place it.
2. **Mandatory Raw UTF-8 Markdown (Anti-`.gdoc` Rule), Authorized Tooling Formats & Runtime Adapters.** All durable textual Meridian sources, dossiers, sheets, blueprints, manuscripts, checkpoints, and inbox handoffs must be raw UTF-8 `.md` files. Explicit Director format requests or task-specific binary outputs (`.docx` reader exports, `.pdf`, `.png`, `.json`) may override `.md` where authorized. **Authorized standing exceptions:** (i) fenced `json meridian:<block_name>` control blocks inside `*_CHECKPOINT.md` (under the single-home rule—surrounding prose must never duplicate or contradict control-block values), and (ii) `.py`, `.toml`, `.json`, and `.jsonl` source, generated schema, and synthetic fixture files strictly inside `Meridian Officer Exchange/Lattice/Tooling/`. Local generated runtime state (`venv`, `__pycache__`, ONNX models, `sr5.sqlite`, eval results) must live strictly inside `.meridian_runtime/` (or `MERIDIAN_RUNTIME`) and never inside `Active Sources/`, `Meridian — Prose/`, or `BRAIN-EXPORT/`. **Zero copyrighted book excerpts** may be written into any Drive-synced source, config, fixture, benchmark, or governance file. **Never** create `.gdoc` stubs or convert durable `.md` authorities into native Google Docs.
   - **A. Antigravity Local Workspace (Primary):** Write and edit raw UTF-8 `.md` files directly via native local filesystem tools (`write_file` / `edit_file`). Never invoke cloud Google Docs plugins to mutate local workspace files.
   - **B. Web/Mobile Gemini Cloud Sessions (Adapter):** When operating in a cloud/web Gemini session without direct local filesystem tools, do **not** refuse `.md` publication merely because local `write_file`/`edit_file` is absent, because direct Drive file-creation is restricted to Workspace containers, or because only read-only Workspace search is initially loaded. **Lazy-tool rule:** Read-only Workspace search is separate from Google Drive upload and file-generation tools—always expand/load the full Google Drive toolset (`drive`) and file-generation/Python tool before concluding you lack write access. **Prohibited shortcut:** Never call `drive:create_file` for `.md` files—it auto-converts `text/markdown` payloads into native Google Docs. Always publish raw `.md` files via the two-step upload path: (1) generate the complete raw UTF-8 `.md` file artifact in the session (via Python or file-generation tool), (2) upload the unmodified `.md` file directly into the exact resolved Google Drive destination folder (`parent_id`) via `drive:upload_file`, (3) verify the uploaded `.md` file by Drive readback (`read_file_content` / metadata check) **including a carrier check confirming a raw Drive file (`drive.google.com/file/d/...` / `text/markdown`) and not a Google Doc (`docs.google.com/document/d/...`)** before archiving any predecessor or closing the turn, and (4) archive any replaced same-role predecessor via Drive rename + move to its mapped provenance folder. Never convert `.md` uploads into Google Docs.
3. **Minimum-Mutation Preflight.** Before creating, editing, uploading, or moving a file:
   - Confirm authorization, target path/folder, lifecycle state, and absence of competing `CURRENT` siblings in the target lane.
   - **Single-Home & Bloat Check (`§2.7`):** Verify against `Canonical Registry`'s registered mandate that the target file is the **sole authoritative home** for the change, that no existing authority or machine schema already governs it, and that the edit does not introduce examples/open lists (`§2.5`), stacked history (`§2.6`), or cross-file restatement.
   - Read the existing file before editing or drafting a successor so headings, anchors, and unaffected text remain verbatim.
   - Collapse compatible edits into the fewest safe file operations: prefer targeted block edits (`edit_file`) for bounded changes to existing local files, and single complete writes/uploads for new files or reconciled successor releases. Avoid create-then-rename churn or repeated micro-patches.
4. **Supersession Archive Coupling & Registry-LAST.** When an approved successor becomes `CURRENT`:
   - Publish and verify all successor `.md` files in their sanctioned lanes first.
   - Identify the exact same-role predecessor (never confusing paired operative carriers such as Character + Narrative dossiers with predecessors), label/rename it `SUPERSEDED` where appropriate, and move it intact into its mapped `Source Provenance` or `Governance Provenance` folder after verifying no active exact-path dependency blocks relocation.
   - Update the sole `CURRENT` `Canonical Registry` **LAST** and verify it by readback. Never delete provenance files without explicit Human/Archibald authorization.
5. **Universal Rules Only (No Examples or Open Lists).** Governing files define universal rules, never illustrative examples. When a concrete case is raised in discussion to explain an intent, abstract the underlying principle into a rule that applies across the entire corpus rather than recording the case in the source. Do not write open-ended lists of instances—if removing an item leaves the rule's meaning unchanged, replace the list with the underlying category or pattern, keeping only closed enumerations where every item is required to define the rule's exact boundary. State prohibitions by the pattern and the harm it causes, so concrete creative choices are always derived from the active story rather than from stock ideas planted in a standing file.
6. **Live-State Only — Overwrite In Place, Never Append Provenance.** Live `CURRENT` governing documents state only the present operative rules and state. Provenance—historical rules, superseded version trails, and cumulative changelogs—lives exclusively inside archived `SUPERSEDED` predecessors in mapped provenance lanes, never inside live documents. When an authorized update modifies, replaces, or retires an existing rule, overwrite or delete the affected text directly in place so every rule exists once in its current form; never leave an obsolete rule intact and staple an addendum, override note, or cumulative diff trail below it. Live document headers carry at most the current release identity, immediate predecessor pointer, and a concise scope note for the current revision alone (replacing, never accumulating, prior release notes). In the `Canonical Registry`, `RELEASE AND PROVENANCE CONTROL` holds only the current release entry plus the single `Prior Lineage` archive pointer, and the `Operational classification / trigger` column states only present-tense exclusive mandate and activation trigger with zero version-diff history or duplicated rule summaries. *(Intentional chronology records, closed historical run snapshots, and `Archive/` provenance remain untouched.)*
7. **Single-Home Authority & Commit Routing.** Every operational rule, schema enum, or multi-step procedure lives in exactly **one** authoritative home—determined by each document's exclusive mandate in `Canonical Registry`:
   - **Default Commit Destination (Change-Type → Sole Home):**
     - *Who owns / officer jurisdiction / firewall / Human gate / release delegation / Director voice* → `Meridian Family Charter` (or the owning `Officer Charter` for internal specialist doctrine)
     - *Where a file lives / directory lane / bootstrap order / conditional load trigger* → `Meridian Officer Exchange — Source Dependency & Handoff Map`
     - *How files are written, verified, routed, or superseded* → `Meridian — File Mutation & Publication Standard`
     - *How subagents, Fresh-Room Relays, or inboxes transport work* → `Meridian — Subagent & Handoff Transport Standard`
     - *What Work executes across Phases 1–5 (cadence, Bastion gate, audit/repair, Phase 5 promotion & closure)* → `Universal Work Execution Protocol`
     - *What Work loads, point-of-use supports, and Forge/Rufus/Atlas authorship tag semantics* → `Lattice — Narrative Prose Generation Required Source Bill`
     - *Thin session bootstrap entrypoint (identity, batched boot order, lane boundary)* → `.agents/skills/<name>/SKILL.md` *(never phase walkthroughs or schema enums)*
     - *Structured control-block fields, closed enums, firewall allowlists, or deterministic lints* → `Meridian Officer Exchange/Lattice/Tooling/` (`schemas/` or `meridian_tools/`)
     - *Specialist domain doctrine, craft voice, or creation method* → That specialist's sole owning carrier in `Canonical Registry`
   - **Schema & Code Beat Prose:** Prose authorities must never restate field enums, allowlists, or invariants already machine-enforced in `Lattice/Tooling/schemas/` or `meridian_tools/`; cite the schema path or CLI command instead.
   - **Cross-Axis Pointer Rule:** When a change spans two axes, commit full substance to the primary owner and touch a second file **only** if its own index, trigger, or plumbing contract would otherwise become factually false—using a single-clause pointer naming the rule and its owner, never copying steps, field lists, or exceptions.

---

## 3. Artifact Roles & Three-State Precision
Where downstream reliance matters, keep three state axes distinct in checkpoints, handoffs, and release headers:
- **Substantive stage:** What the content is (`proposal`, `verified first draft`, `developed manuscript`, `approved source`).
- **Publication state:** `READY TO PUBLISH` → `PUBLISHED / VERIFIED` (readback confirmed) or `FAILED / BLOCKED`.
- **Review / acceptance state:** Specific domain verdict (`CHARACTER-CANON OK`, `LORE OK`, `MECHANICS OK`, `PROSE OK / INQUISITION CLEAR`, Virgil macro review) or `Human-accepted`, scoped to the exact revision inspected. A verified file write or inbox delivery never implies specialist review or canon promotion.

| Artifact Role | Permitted Downstream Reliance | Sanctioned Lane |
|---|---|---|
| **Governing source** | Registered or owner-approved rule, charter, method, dossier, sheet, or lore reference within its jurisdiction | Mapped Governance, Officer `Active Sources/`, `Production Artifacts/`, or `Meridian — Characters/<Character>/` |
| **Control-plane tooling & schemas** | Schema validators, Tier 1–3 evals, synthetic fixtures, SR5 RAG CLI (source only; runtime state in `.meridian_runtime/`) | `Meridian Officer Exchange/Lattice/Tooling/` |
| **Conception / Run input** | Director anchors, expressly settled decisions, optional Blueprint proposals, or commissioned Atlas Run | Sanctioned `Meridian — Prose/`, `Meridian — Artifact Storage/`, or character story folder |
| **Production checkpoint** | Verified run state, fenced `json meridian:*` control blocks, outline, open findings, and exact next action for cold resume | Owning production folder (`*_CHECKPOINT.md`) |
| **Production output** | Exact deliverable manuscript revision (`*_MANUSCRIPT.md`) and optional requested `.docx` export | Owning production folder (`Meridian — Prose/` or `Meridian — Characters/<Character>/`) |
| **Handoff communication** | Addressed bounded request, verdict, or reply | `Meridian Officer Exchange/Inboxes/<Recipient> - Inbox/` (or clean-context subagent return) |

---

## 4. Failure Triage, Recovery & Working Copies
If a write, upload, or edit fails or a session is interrupted:
- **Target-match / edit conflict:** Re-read the target lines on disk via `read_file` before retrying `edit_file`.
- **Uncertain write/upload outcome:** Always read back the target file or folder listing before replaying; never duplicate appended movements or blindly replay file uploads/moves.
- **Path / permission fault:** Verify the exact workspace-relative path or Drive folder ID (using `-LiteralPath` and `-Encoding UTF8` if PowerShell is involved). Never invent fallback folders.
- **Non-destructive working copy (last resort only):** If a complex restructuring risks corrupting a large `CURRENT` file, keep the original intact, write a clearly labeled `NONOPERATIVE WORKING COPY` only when necessary, verify the diff, and promote cleanly without leaving duplicate `CURRENT` files behind.

---

## 5. Verification by Readback & Release-Body Hygiene
Never report a write, upload, move, or release as `PUBLISHED / VERIFIED` until readback confirms:
1. Exact workspace-relative path (or verified Drive filename + sanctioned parent folder);
2. Intact UTF-8 Markdown content (`.md`, not converted to `.gdoc`) with intended changes applied once and unaffected sections preserved;
3. Truthful version/lifecycle header (no residual `DRAFT` / `CANDIDATE` banners or stale self-version numbers contradicting `CURRENT` status) and completed predecessor archival + `Canonical Registry` alignment where applicable.
