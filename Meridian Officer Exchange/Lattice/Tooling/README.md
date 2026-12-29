# Meridian — Control-Plane Schemas, Tiered Evals & SR5 Hybrid RAG Tooling

- **Owner:** Lattice — Systems Officer
- **Source Lane (Drive-synced, small text only):** `Meridian Officer Exchange/Lattice/Tooling/`
- **Runtime Lane (local-only, excluded from Brain Export & Active Sources):** `D:\Drive\Meridian\.meridian_runtime\` (overridable via `MERIDIAN_RUNTIME`; repo root resolved via `MERIDIAN_ROOT` or by walking up to `GEMINI.md`).

---

## 1. Purpose & Authority Boundary
This tooling adds three local capabilities **without changing Meridian's deterministic authority model**:
1. **Control-Plane Schemas (`meridian-ctl`):** Strict Pydantic v2 validation (`extra="forbid"`) and consumer-profile firewall enforcement for fenced `json meridian:<block>` control blocks inside `*_CHECKPOINT.md`. Manuscripts, dossiers, sheets, Charters, and craft voices stay raw UTF-8 `.md`.
2. **Tiered Evals (`meridian-evals`):** Tier 1 zero-cost deterministic lints (`L01–L10`), Tier 2 blind golden fixture replay (16 synthetic defect/control pairs), and Tier 3 synthetic Phase 4 canary. Evals gate contract compliance and known regressions—**never** prose length, style scores, or word-count quotas.
3. **SR5 Hybrid RAG (`sr5-search`):** Local-only hybrid retrieval (SQLite `FTS5` BM25 + `sqlite-vec` ONNX `BAAI/bge-small-en-v1.5` 384d + RRF `k=10`) strictly over `Shadowrun Books/*.txt`. Every hit carries `evidence_label: "UNVERIFIED_LOCATOR"` and must be verified by direct slice read (`≤400` lines) before assigning an Atlas Switchboard label (`SECTION-VERIFIED` / `RULE-VERIFIED`).

**Hard Preserve:** Zero vector indexing of `Canonical Registry`, Charters, Forge dossiers, Rufus sheets, checkpoints, or manuscripts. Zero `.pdf` reads. Zero copyrighted text in Drive-synced files.

---

## 2. Runtime Environment & Hygiene
- **Interpreter & Venv:** `.meridian_runtime\python\python.exe` (portable Python 3.12.16) + `.meridian_runtime\venv\`
- **Wrappers:** `.meridian_runtime\venv\Scripts\meridian-ctl.cmd`, `meridian-evals.cmd`, `sr5-search.cmd` (automatically set `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPYCACHEPREFIX=.meridian_runtime\pycache`).
- **Offline Models:** `.meridian_runtime\models\` (`HF_HUB_OFFLINE=1`, `local_files_only=True`).
- **SR5 Index:** `.meridian_runtime\sr5_index\sr5.sqlite` + `manifest.json`.
- **Eval Outputs:** `.meridian_runtime\evals\results\` + `baseline.json`.
- **Unit Tests:** `.meridian_runtime\venv\Scripts\python.exe -B -m pytest "Meridian Officer Exchange/Lattice/Tooling/tests"` (`-p no:cacheprovider`, `-B` avoids `__pycache__` inside Drive-synced source).

---

## 3. CLI Quick Reference

### `meridian-ctl` (exit `0` ok, `1` validation/firewall failure, `2` usage/IO error)
- `meridian-ctl extract <checkpoint> --block <name>... [--profile <profile>] [--officer <name>]`
  - **Profiles (allowlists):**
    - `scourge`, `bastion`, `forge_p4`, `atlas_p4`, `rufus_p4`: `{run_contract, firewalls}` (`bastion_brief` is strictly **DENIED** with exit `1` / `FIREWALL`)
    - `phase5_promoter`: `{run_contract, phase4_verdicts}` (each specialist's latest round, filtered to officer's deltas when `--officer` is set; adds `coupled_conflicts` summary whenever any latest verdict flags `conflict_flag: true`)
    - `archibald_closure`: `{run_contract, phase4_verdicts (summary), phase5_receipt}`
- `meridian-ctl slice <checkpoint> --block <name>` — returns 1-based `{start_line, end_line}`.
- `meridian-ctl validate <checkpoint> [--strict]` — validates all blocks, cross-block invariants (`run_id`, SHA chain, Phase ≥3 Bastion fulfillment), and single-home prose contradictions.
- `meridian-ctl validate-json --model <name> <file-or-stdin>` — validates a subagent's JSON return (max 2 repair retries via `send_message`; zero silent coercion).
- `meridian-ctl hash <file>` — exact-byte SHA-256.
- `meridian-ctl backfill <legacy_checkpoint> --out <.meridian_runtime/scratch/...>` — dry-run only; refuses `--out` outside runtime scratch.
- `meridian-ctl registry --json` — derives inventory JSON on demand from the sole `CURRENT` `Canonical Registry`.
- `meridian-ctl editorial scan <units...> [--units-dir <dir>] [--out-sweep <md>] [--chunk-max-bytes 40000] [--chunk-max-lines 750]` — computes per-unit metrics, SHA-256 hashes, pre-computed safe `read_file` chunk ranges, Stage 2 ingest mode, and Layer 5 deterministic saturation/name/orthographic sweeps (zero LLM tokens).
- `meridian-ctl editorial compile <units...> --out <book.md> [--book-title <title>] [--verify-hashes <json>]` — deterministically compiles modular working units into one UTF-8 book `.md` (enforcing zero residual standalone headers/draft banners, sequential chapter numbering, word-count parity, and compiled boundary map).

### `meridian-evals`
- `meridian-evals lint [--l04-fail]` — runs `L01–L10` (~1.5s, $0).
- `meridian-evals tier2 manifest [--pillar <keyword>]` — builds blind fixture manifest in runtime scratch.
- `meridian-evals tier2 score <results_dir> [--save-baseline]` — computes schema validity %, defect recall, control FP %, and firewall leaks (must be `0`).
- `meridian-evals tier3 prepare` — creates frozen synthetic canary run in `.meridian_runtime/scratch/canary_run/`.

### `sr5-search` (zero default preload; on-demand only)
- `sr5-search index [--book <id>] [--rebuild] [--model BAAI/bge-small-en-v1.5]` — atomic write-and-swap indexing (full or incremental single-book).
- `sr5-search query "<q>" [--book <id>] [--domain <tag>] [--content-type <type>] [--include-spoilers] [--mode hybrid|lexical|semantic] [--top-k 8] [--expand N] --json`
- `sr5-search bench` — evaluates Recall@5, MRR@5, latency, and 20-hit line-anchor spot-check.

---

## 4. Eval Trigger Policy & Graceful Degradation
- **Tier 1 (`meridian-evals lint`):** Run before every governance, protocol, `Active Sources/`, skill, or schema release.
- **Tier 2 (`pillar_refs`-filtered):** Run matching fixtures before registering any successor of `Literary_voice`, `Direction: *`, `Work — Final Prose Refinement Protocol`, Phase 4 dispatch wording, or officer `SKILL.md`.
- **Tier 3 (Canary):** Run only on model swaps, Antigravity runtime updates, or major pipeline rewrites.
- **Graceful Degradation:** If Python tooling is unavailable at runtime, **Work** and permanent officers fall back seamlessly to Meridian's standard Markdown-convention flow and log `control_validation: "SKIPPED_TOOLING_UNAVAILABLE"` in `*_CHECKPOINT.md`.
