# GEMINIAN — FILE MUTATION & PUBLICATION STANDARD
**Version:** v3.4 — CURRENT | 21 December 2026
**Workspace path:** `Geminian Officer Exchange/Lattice/Active Sources/Geminian — File Mutation & Publication Standard v3.4 — CURRENT.md`
**Owner:** Lattice — Systems Officer · Records custodian: Archibald
**Immediate predecessor:** `Geminian — File Mutation & Publication Standard v3.3 — SUPERSEDED.md` (retained intact in `Lattice — Source Provenance/`, along with `v3.2`, `v3.1`, `v3.0`, and earlier v2.0/v1 consolidated predecessors).
**Release scope:** Director-authorized Gate D1 cutover (§2.2 & §3): authorizes fenced `json geminian:<block>` control blocks inside `*_CHECKPOINT.md` (under the single-home rule), authorizes `.py`, `.toml`, `.json`, and `.jsonl` source/schema/fixture files strictly inside `Geminian Officer Exchange/Lattice/Tooling/`, confines local runtime state (`venv`, caches, ONNX models, `sr5.sqlite`, eval outputs) strictly to `.geminian_runtime/` (never inside `Active Sources/` or `BRAIN-EXPORT/`), and prohibits copyrighted sourcebook excerpts in Drive-synced files. All `v3.3` controls, Web/Mobile adapter rules, readback verification, and Registry-LAST rules remain verbatim.
**Scope:** Mandatory operational write, edit, publication, and recovery standard for all permanent Geminian officers, clean-context subagents, and Work production sessions across both Antigravity local workspaces and Web/Mobile Gemini cloud sessions.

---

## 1. Purpose & Core Model
Keep repository writes minimal, atomic, non-destructive, and verifiable across sessions without relying on chat memory.

`RESOLVE DESTINATION & STATE → MINIMIZE MUTATIONS → EXECUTE WRITE / UPLOAD → VERIFY BY READBACK → ARCHIVE PREDECESSOR & UPDATE REGISTRY LAST`

This standard governs file execution mechanics only; it never transfers substantive specialist ownership, canon approval, or Archibald destructive-deletion authority.

---

## 2. Mandatory Geminian Publication Controls

1. **Destination Before Write (No Root Fallback).** Resolve the exact authorized writable directory from `Canonical Registry`, `Exchange Map`, or explicit Director instruction before writing. Neither `Geminian/` repository root (apart from root `GEMINI.md` and the non-authoritative `.geminian_runtime/` local tooling runtime lane), officer `Inboxes/` (for durable artifacts), Antigravity `brain/<conversation-id>/` session artifacts, nor external OS folders (`Desktop`, `Temp`) are implicit fallbacks for durable Geminian files. If a destination is genuinely ambiguous, **HOLD** only the affected write, preserve unaffected work, and ask the Director concisely where to place it.
2. **Mandatory Raw UTF-8 Markdown (Anti-`.gdoc` Rule), Authorized Tooling Formats & Runtime Adapters.** All durable textual Geminian sources, dossiers, sheets, blueprints, manuscripts, checkpoints, and inbox handoffs must be raw UTF-8 `.md` files. Explicit Director format requests or task-specific binary outputs (`.docx` reader exports, `.pdf`, `.png`, `.json`) may override `.md` where authorized. **Authorized standing exceptions:** (i) fenced `json geminian:<block_name>` control blocks inside `*_CHECKPOINT.md` (under the single-home rule—surrounding prose must never duplicate or contradict control-block values), and (ii) `.py`, `.toml`, `.json`, and `.jsonl` source, generated schema, and synthetic fixture files strictly inside `Geminian Officer Exchange/Lattice/Tooling/`. Local generated runtime state (`venv`, `__pycache__`, ONNX models, `sr5.sqlite`, eval results) must live strictly inside `.geminian_runtime/` (or `GEMINIAN_RUNTIME`) and never inside `Active Sources/`, `Geminian — Prose/`, or `BRAIN-EXPORT/`. **Zero copyrighted book excerpts** may be written into any Drive-synced source, config, fixture, benchmark, or governance file. **Never** create `.gdoc` stubs or convert durable `.md` authorities into native Google Docs.
   - **A. Antigravity Local Workspace (Primary):** Write and edit raw UTF-8 `.md` files directly via native local filesystem tools (`write_file` / `edit_file`). Never invoke cloud Google Docs plugins to mutate local workspace files.
   - **B. Web/Mobile Gemini Cloud Sessions (Adapter):** When operating in a cloud/web Gemini session without direct local filesystem tools, do **not** refuse `.md` publication merely because local `write_file`/`edit_file` is absent, because direct Drive file-creation is restricted to Workspace containers, or because only read-only Workspace search is initially loaded. **Lazy-tool rule:** Read-only Workspace search is separate from Google Drive upload and file-generation tools—always expand/load the full Google Drive toolset (`drive`) and file-generation/Python tool before concluding you lack write access. **Prohibited shortcut:** Never call `drive:create_file` for `.md` files—it auto-converts `text/markdown` payloads into native Google Docs. Always publish raw `.md` files via the two-step upload path: (1) generate the complete raw UTF-8 `.md` file artifact in the session (via Python or file-generation tool), (2) upload the unmodified `.md` file directly into the exact resolved Google Drive destination folder (`parent_id`) via `drive:upload_file`, (3) verify the uploaded `.md` file by Drive readback (`read_file_content` / metadata check) **including a carrier check confirming a raw Drive file (`drive.google.com/file/d/...` / `text/markdown`) and not a Google Doc (`docs.google.com/document/d/...`)** before archiving any predecessor or closing the turn, and (4) archive any replaced same-role predecessor via Drive rename + move to its mapped provenance folder. Never convert `.md` uploads into Google Docs.
3. **Minimum-Mutation Preflight.** Before creating, editing, uploading, or moving a file:
   - Confirm authorization, target path/folder, lifecycle state, and absence of competing `CURRENT` siblings in the target lane.
   - Read the existing file before editing or drafting a successor so headings, anchors, and unaffected text remain verbatim.
   - Collapse compatible edits into the fewest safe file operations: prefer targeted block edits (`edit_file`) for bounded changes to existing local files, and single complete writes/uploads for new files or reconciled successor releases. Avoid create-then-rename churn or repeated micro-patches.
4. **Supersession Archive Coupling & Registry-LAST.** When an approved successor becomes `CURRENT`:
   - Publish and verify all successor `.md` files in their sanctioned lanes first.
   - Identify the exact same-role predecessor (never confusing paired operative carriers such as Character + Narrative dossiers with predecessors), label/rename it `SUPERSEDED` where appropriate, and move it intact into its mapped `Source Provenance` or `Governance Provenance` folder after verifying no active exact-path dependency blocks relocation.
   - Update the sole `CURRENT` `Canonical Registry` **LAST** and verify it by readback. Never delete provenance files without explicit Human/Archibald authorization.

---

## 3. Artifact Roles & Three-State Precision
Where downstream reliance matters, keep three state axes distinct in checkpoints, handoffs, and release headers:
- **Substantive stage:** What the content is (`proposal`, `verified first draft`, `developed manuscript`, `approved source`).
- **Publication state:** `READY TO PUBLISH` → `PUBLISHED / VERIFIED` (readback confirmed) or `FAILED / BLOCKED`.
- **Review / acceptance state:** Specific domain verdict (`CHARACTER-CANON OK`, `LORE OK`, `MECHANICS OK`, `PROSE OK / INQUISITION CLEAR`, Virgil macro review) or `Human-accepted`, scoped to the exact revision inspected. A verified file write or inbox delivery never implies specialist review or canon promotion.

| Artifact Role | Permitted Downstream Reliance | Sanctioned Lane |
|---|---|---|
| **Governing source** | Registered or owner-approved rule, charter, method, dossier, sheet, or lore reference within its jurisdiction | Mapped Governance, Officer `Active Sources/`, `Production Artifacts/`, or `Geminian — Characters/<Character>/` |
| **Control-plane tooling & schemas** | Schema validators, Tier 1–3 evals, synthetic fixtures, SR5 RAG CLI (source only; runtime state in `.geminian_runtime/`) | `Geminian Officer Exchange/Lattice/Tooling/` |
| **Conception / Run input** | Director anchors, expressly settled decisions, optional Blueprint proposals, or commissioned Atlas Run | Sanctioned `Geminian — Prose/`, `Geminian — Artifact Storage/`, or character story folder |
| **Production checkpoint** | Verified run state, fenced `json geminian:*` control blocks, outline, open findings, and exact next action for cold resume | Owning production folder (`*_CHECKPOINT.md`) |
| **Production output** | Exact deliverable manuscript revision (`*_MANUSCRIPT.md`) and optional requested `.docx` export | Owning production folder (`Geminian — Prose/` or `Geminian — Characters/<Character>/`) |
| **Handoff communication** | Addressed bounded request, verdict, or reply | `Geminian Officer Exchange/Inboxes/<Recipient> - Inbox/` (or clean-context subagent return) |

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
