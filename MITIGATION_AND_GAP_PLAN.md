# Mitigation & Gap Plan — From Current State to Usable CAM_Grok on GitHub

**Target Repository:** https://github.com/deesatzed/CAM_Grok.git (new, separate repo)  
**Source Material:** Current checkout under `/Volumes/WS4TB/CAM_grok_build/CAM_Codx/codex-cam-methodology-impl` (currently tracking `deesatzed/CAM_Codx`)  
**Date of Analysis:** 2026-05-29 (based on live `git status`, ruff output, file contents)  
**Goal:** Transform the existing implementation into a self-contained, clone-and-use, Grok-discoverable four-tool CAM librarian that can be published without machine-specific artifacts, legacy path pollution, or "vaporware" status.

**Core Principle (unchanged):** Grok controls. Tests arbitrate. Markdown remembers. CAM librarian cites. No mock data, no placeholders, no fabrication.

---

## Authorization Record (2026-05-29)

**User decisions received:**

1. Approved all 6 explicit decision points in Section 4.
2. Full approval and authorization to execute the plan.
3. Additional requirement: "we will also need a showpiece".

All prior open decisions in the plan are now locked per this authorization. Execution follows the ordered workstreams below. The showpiece requirement is added as **Workstream D** (see updated sections 2 and 6).

No destructive operations, git history surgery, or file rewrites that affect publishable content will occur until the first validation gate in Workstream A passes and the chosen history strategy is confirmed in writing.

---

## 1. Executive Gap Summary (Evidence-Based)

### What is currently blocking "more than vaporware + usable + publishable"

| Gap Category | Specific Issue | Evidence | Impact on New Repo |
|--------------|----------------|----------|--------------------|
| **P0 — Publish Hygiene** | Hardcoded absolute local paths in config + docs | `.grok/config.toml:2`, `.mcp.json:7-9`, README.md:203+, HANDOFF_*.md, PROGRESS.md, build_to_do_checklist.md (dozens of `/Volumes/WS4TB/WS4TBr/...` and `/Users/o2satz/...`) | Will expose private machine layout on public GitHub. Immediate blocker. |
| **P0 — Publish Hygiene** | Generated corpus data not excluded | `data/claw.db` (28MB+), `instances/*/claw.db`, `data/mining_registry.json`, `instances/.DS_Store`. Not caught by current `.gitignore` patterns for subdirs. `git check-ignore` confirms not ignored. | Cannot ship 28MB+ local DBs + private instances in a new public repo. |
| **P0 — Publish Hygiene** | Git history & remote bound to parent workspace | `git remote -v` shows `origin https://github.com/deesatzed/CAM_Codx.git`. Current branch `feature/initial-impl` is 1 ahead. | New `CAM_Grok` repo must be a clean, independent root. Cannot simply `git push` to a different remote. |
| **P0 — Functional Usability** | Grok MCP integration not healthy | `grok mcp doctor cam_cam --json` fails handshake; `projectTrusted: false`; `grok -p` gets `FS_PERMISSION_DENIED`; project `.grok/config.toml` reports `server_count: 0`. | The primary controller (Grok) cannot actually use the four tools today. This is the definition of "vaporware" for the stated purpose. |
| **P1 — Functional Usability** | Lint debt (exactly 16 findings) | `ruff check .` reports 2 E402 (db.py), 12 F401, 1 F541, 1 F841. All in src/tests/tools. | Prevents treating verification suite as green; violates project "tests arbitrate" rule for any release. |
| **P1 — Contract Freshness** | Control documents mix old Codex + new Grok reality | `GOAL.md` still targets old `WS4TBr` + Codex showpiece; many handoffs + build checklist + docs/plans still reference Codex paths and old workspace; package metadata in pyproject.toml still says "OpenAI Codex CLI". | New users cloning `CAM_Grok` will be confused about the active controller. |
| **P1 — Usability** | Config files contain machine-specific env | `.grok/config.toml` and `.mcp.json` hard-wire PYTHONPATH + DB paths. No template or "first run" guidance. | Fresh clone on any other machine will fail Grok discovery and connected mode immediately. |
| **P2 — Scope** | Package name vs new repo identity | `claw_codex_mcp` + `cam-codex-mcp` console script retained as "compatibility". No decision recorded on whether to rename for Grok-native identity. | Public repo named `CAM_Grok` shipping a package still called `claw_codex_mcp` creates naming confusion. |
| **P2 — Documentation** | Historical handoff bloat | 10+ files in `meta/` + dated HANDOFF_*.md + NON_TECH_ASSESSMENT deleted in working tree. | Noise for new contributors; some contain the very local paths we must excise. |

**Current verified green local state (from HANDOFF_LATEST + live commands):**
- 131 pytest tests pass
- `python tools/product_smoke.py` → PRODUCT SMOKE PASS (standalone + connected modes)
- `python tools/grok_controller_smoke.py --skip-headless` → GROK CONTROLLER SMOKE PASS
- `git diff --check` passes
- Four-tool ceiling enforced
- Honest standalone mode (no fabrication)

These are real, but they are **local-orchestrator-only**. The Grok controller path (the entire reason for the Grok migration) is not yet usable end-to-end.

---

## 2. Target Definition of "Usable" for the New CAM_Grok Repo

A fresh clone of https://github.com/deesatzed/CAM_Grok.git on a clean machine must allow:

1. `python -m pip install -e ".[dev]"` succeeds.
2. `python -m claw_codex_mcp --version` prints `0.1.0` (or updated).
3. `pytest tests/codex_mcp/ -q` reports 100% pass (or explicit action plan + waiver for any <100%).
4. `python tools/product_smoke.py` reports PASS in both modes.
5. `grok inspect --json` (after user runs `grok login` + trusts the project) discovers the repo-local `.grok/config.toml` or `.mcp.json` without machine-specific paths blowing up.
6. The four tools are actually callable by Grok (or at minimum the skip-headless smoke + a documented "first Grok turn" that exercises `cam_decisions_search` + `cam_record_outcome` in standalone mode).
7. README + AGENTS.md + one new `SETUP.md` give a complete, path-agnostic onboarding that results in Grok seeing the CAM librarian.
8. No private paths, no 28MB DBs, no `.DS_Store`, no OpenRouter keys, no local `/Users/` or `/Volumes/` strings in committed files.
9. The repo tells the truth about its relationship to CAM_CAM (optional external corpus producer, not a submodule or vendored dependency).
10. A reproducible **showpiece** exists (documented in `docs/showpieces/`) that demonstrates at least one full value-creating cycle (recall or decisions search → provenance citation in IMPLEMENT.md → application → verification → `cam_record_outcome` write) using the published artifact with Grok (standalone mode acceptable for v0.1 publish). The showpiece log must be human-auditable and reproducible from the committed files.

Until the above is demonstrable on a fresh clone + real Grok session, the artifact remains closer to "research artifact + local prototype" than "usable published tool".

---

## 3. Four Ordered Workstreams (Do Not Reorder Without New Decision)

Showpiece (Workstream D) is now mandatory per authorization. It may run in parallel with B and C once A has produced a safe staging tree, but the final publish gate requires a completed, committed showpiece.

### Workstream A — Publish Hygiene & Clean Repo Split (P0 — must precede any push)
**Objective:** Produce a new git root for `CAM_Grok` that contains only intentional, portable, public-safe content.

**Key Steps (each with validation gate):**
- A.1 Decide history strategy (user decision required).
  - Option 1 (recommended for cleanliness): Use `git subtree split` or `git filter-repo` to extract only the `codex-cam-methodology-impl` tree as new root, then rewrite paths in one pass.
  - Option 2: Fresh `git init` in a staging directory, copy only the desired files (explicit allow-list), create root commit.
  - Gate: No local absolute paths remain in any committed file; `git log --all --full-history -- "**/Volumes/**" | wc -l` == 0 after rewrite.
- A.2 Create / update `.gitignore` to definitively exclude:
  - `data/`, `instances/`, `*.db` (recursive), `cag_caches/`, `mining_registry.json`, `__pycache__/`, `.ruff_cache/`, all handoff-generated large artifacts.
  - Gate: `git status --porcelain` on a fresh export shows zero untracked large binaries or machine dirs.
- A.3 Excise or parameterize all machine paths.
  - Convert `.grok/config.toml` and `.mcp.json` into templates (e.g. `config.toml.example`, `mcp.json.example`) with `{{PROJECT_ROOT}}` or clear "replace with your path" markers + instructions in SETUP.md.
  - Audit and rewrite (or delete) every reference in README, all docs/, all meta/, PROGRESS.md, GOAL.md, build_to_do_checklist.md, HANDOFF files.
  - Gate: `grep -r "/Volumes/\|/Users/\|WS4TBr" . --include="*.md" --include="*.toml" --include="*.json" | wc -l` == 0 in the final tree (excluding any intentionally kept legacy baseline files that are clearly marked).
- A.4 Decide fate of `meta/` historical handoffs and `baselines/`.
  - Gate: Explicit list of files that will be in the first root commit of CAM_Grok.
- A.5 Decide package / CLI rename (user decision).
  - Keep `claw_codex_mcp` for now (compatibility) or introduce `cam_grok_mcp` / `grok_cam`?
  - Gate: pyproject.toml, console_scripts, import paths, and all docs agree on the chosen name.

**Validation after A complete:** A completely new local clone of the prepared tree passes `python tools/product_smoke.py` and `git diff --check` with zero machine strings.

### Workstream B — Make Grok Integration Actually Usable (P0 — the "vaporware" fix)
**Objective:** Close the gap between "Grok discovers the config" and "Grok can call the four tools in a real turn and the rescue_ladder / outcome flow works."

**Key Steps:**
- B.1 Resolve Grok auth + trust locally first (user action: `grok login`, approve project in UI).
  - Gate: `grok inspect --json` shows `projectTrusted: true` and the repo-local config is the active source for `cam_cam`.
- B.2 Diagnose and fix why project `.grok/config.toml` reports `server_count: 0` while user config has the server.
  - Likely causes: path escaping in toml, PYTHONPATH not resolved relative to project root, Grok's MCP doctor logic preferring `~/.grok` over project.
  - Add diagnostic output or a `tools/grok_mcp_doctor_fix.py` helper if needed.
  - Gate: `grok mcp doctor cam_cam --json` reports healthy handshake and `server_count: 1` from the project file.
- B.3 Exercise at least one full Grok turn that calls `cam_decisions_search` + `cam_record_outcome` (standalone mode) and leaves an audit trail in `IMPLEMENT.md`.
  - Use `grok -p "..."` or interactive after trust is fixed.
  - Gate: Transcript + resulting `IMPLEMENT.md` + local `~/.cam_codex_mcp/codex_outcome_log.db` row exist and are human-auditable. No `FS_PERMISSION_DENIED`.
- B.4 Update `tools/grok_controller_smoke.py` and its test to cover the healthy doctor case (not just `--skip-headless`).
  - Gate: Smoke passes without the `--skip-headless` flag once auth is healthy.

**Validation:** A real Grok session (not just local pytest) successfully lists the four `cam_*` tools and calls at least two of them in a single turn.

### Workstream C — Documentation, Contract & Lint Refresh (P1 — required before "usable" claim)
**Objective:** New clone experience is coherent and the project tells the truth about its current maturity.

**Key Steps:**
- C.1 Fix all 16 ruff findings (mostly mechanical F401/E402 + two logic nits).
  - Run `ruff check --fix`, manually repair the E402 import ordering in db.py and the F541/F841 in verify_claim_5.
  - Gate: `python -m ruff check .` exits 0 with zero findings. Re-run full test suite after.
- C.2 Create `SETUP.md` (or expand README "Getting Started" section) that is the single source of truth for:
  - Fresh clone → install → Grok login → trust project → first successful tool call.
  - How to point at a real CAM_CAM corpus later (without hardcoding).
  - Standalone mode as the zero-dependency starting point.
  - Gate: A person who has never seen the repo before can follow it end-to-end on a fresh machine and reach a working `grok mcp doctor` state.
- C.3 Reconcile control documents:
  - Mark or archive GOAL.md (it was for the old Codex + MCP-Cortex showpiece).
  - Update or snapshot the build_to_do_checklist.md with current Grok reality and note which gates are now "historical".
  - Update pyproject.toml description to reflect Grok as controller.
  - Decide whether to keep or prune `meta/` handoffs in the new repo root.
  - Gate: README + AGENTS.md + SETUP.md form a consistent story with zero references to the old WS4TBr workspace or Codex as active controller.
- C.4 Add a minimal CI stub (even if just a GitHub Actions workflow that runs pytest + ruff + product_smoke on Linux/macOS).
  - Gate: Workflow file exists and passes on the prepared branch before first push.

### Workstream D — Reproducible Showpiece (Required for "usable" publish)

**Objective:** Prove with a committed, human-auditable artifact that the published CAM_Grok artifact delivers on its core promise (recall/decisions search with provenance → cited application → outcome recorded) when used by Grok.

**Definition of a valid v0.1 showpiece (locked by authorization):**
- Starts from a clean clone or the prepared staging tree.
- Exercises at least `cam_decisions_search` (or `cam_recall` if a real small corpus slice is used) + `cam_provenance` + `cam_record_outcome`.
- Forces an explicit provenance line (with denominator) to be written into `IMPLEMENT.md` **before** any pattern is applied.
- Runs a verification step (test/lint/smoke) after the change.
- Records the outcome via the native MCP tool (writes to local `~/.cam_codex_mcp/codex_outcome_log.db` in standalone mode).
- Produces a dated log under `docs/showpieces/` containing:
  - Exact commands / Grok prompts used
  - Transcripts or tool call traces (sanitized)
  - Before/after of `IMPLEMENT.md`
  - The resulting outcome row ID
  - Any remaining limitations (e.g., "executed after Grok trust was established")
- Does **not** require a live CAM_CAM corpus or authenticated headless Grok for the first publish (standalone + documented controller turn is sufficient). Full rescue_ladder E2E with auth can be a follow-up showpiece.

**Non-goals for the first showpiece:**
- No requirement to close the bandit loop against a real `claw.db` (that stays optional).
- No new tools or surface expansion.
- No mock data — all tool calls are real against the published code.

**Validation gate for D:**
- The showpiece log + all referenced artifacts (IMPLEMENT.md diff, outcome DB row export, etc.) are committed in the tree that becomes the root of CAM_Grok.
- A fresh clone following only the published docs can reproduce the showpiece steps and reach the same outcome record.

---

## 4. Explicit User Decision Points — STATUS: ALL APPROVED (2026-05-29)

Per user message: "1. Approved all 6, 2. Approved and Authorized 3. we will also need a showpiece"

All six decisions are locked. Full execution authorization granted. Showpiece added as Workstream D (see above).

Workstream A execution may now begin, following the ordered steps and validation gates. No step advances without its gate passing against real commands.

---

## 5. Pre-Push Verification Checklist (Final Gate Before `git push` to CAM_Grok)

Run this sequence on the prepared tree. Every item must be green or have an explicit recorded waiver.

- [ ] `python -m ruff check .` exits 0
- [ ] `pytest tests/codex_mcp/ -q` reports 131 passed (or updated count) with 0 failures
- [ ] `python tools/product_smoke.py` → "PRODUCT SMOKE PASS"
- [ ] `python tools/grok_controller_smoke.py --skip-headless` → "GROK CONTROLLER SMOKE PASS"
- [ ] `git diff --check` exits 0
- [ ] `grep -rI --include="*.md" --include="*.toml" --include="*.json" --include="*.py" "/Volumes/\|/Users/\|WS4TBr\|o2satz" . | wc -l` == 0 (excluding any intentionally preserved baseline files clearly marked as historical)
- [ ] `data/` and `instances/` do not appear in `git ls-files`
- [ ] `.grok/config.toml` and `.mcp.json` are either templates or gitignored with clear examples committed
- [ ] `AGENTS.md` declares Grok as primary controller with no contradictory legacy lines
- [ ] README + new SETUP.md contain only relative or `$HOME`-based guidance
- [ ] `pyproject.toml` description and metadata are consistent with "Grok-CAM" identity
- [ ] At least one full verification run was performed after the last path-rewrite pass
- [ ] User has reviewed and approved the final file list for the first root commit of CAM_Grok

---

## 6. Post-Clone Validation (What Must Work on a Fresh Machine)

After the first push, on a different machine/account:

1. `git clone https://github.com/deesatzed/CAM_Grok.git`
2. `cd CAM_Grok`
3. Follow SETUP.md exactly
4. Reach a state where `grok inspect --json` lists the project and at least `cam_decisions_search` can be called successfully via Grok (standalone mode is acceptable for first publish)
5. All four tools are visible via `grok mcp doctor cam_cam --json` or equivalent

Any gap discovered here becomes a P0 issue in the new repo.

---

## 7. Risk Register Specific to This Publish

- **R-A** Re-introduction of phantom references during doc cleanup.
- **R-B** Grok-side MCP config resolution logic changes between now and when trust is fixed (external dependency risk).
- **R-C** Large binary history accidentally included if filter-repo / subtree split is done incorrectly.
- **R-D** CAM_CAM corpus path guidance becomes stale the moment the user moves or re-mines their local DB (mitigation: emphasize environment variables + standalone mode as the supported starting point).
- **R-E** Package rename decision made too late causes import breakage in any downstream skills that already reference `claw_codex_mcp`.

All of the above must have mitigation steps recorded before the push.

---

## 8. How to Proceed (Post-Authorization)

Authorization received 2026-05-29. All decisions locked. Showpiece requirement added as Workstream D.

**Current phase:** Preparing to execute Workstream A (Publish Hygiene & Clean Repo Split).

**Immediate next micro-step (proposed):**
- Confirm the exact safe mechanism for producing the clean root for https://github.com/deesatzed/CAM_Grok.git (see todo A1).
- Recommended default (maximum safety, full control, zero risk of blob/history leakage): Fresh `git init` in a dedicated staging directory + explicit allow-list copy of only the files intended for the public repo. This produces a true root commit with clean history.
- Alternative (if full history desired): `git subtree split` or `git filter-repo` with aggressive path rewriting + blob pruning, followed by identical allow-list audit.

Once the mechanism is confirmed in writing, the first concrete action will be:
1. Non-destructive full audit of every file that would enter the new root (path strings + binary size).
2. Creation of the staging area.
3. Execution of A.1–A.5 with gates.

All subsequent steps will be tracked in an execution checklist (to be created next) with one runnable validation command per gate.

This plan contains no time estimates. Progress only when gates are green.

---

**End of Mitigation & Gap Plan**