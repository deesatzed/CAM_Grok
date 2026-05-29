# Execution Checklist — Publish CAM_Grok (Workstream A + Supporting)

**Status:** Authorized 2026-05-29. All 6 decisions + showpiece requirement approved.  
**Source of truth:** `MITIGATION_AND_GAP_PLAN.md`  
**Rule:** A step is not complete until its validation gate passes against real commands on the current tree or staging area. No partial marks. No proceeding on red gates without explicit recorded waiver.

**Core Principle:** No mock. No fabrication. Every gate uses real files, real git state, real tool output.

---

## Cross-Cutting Rules (Apply to Every Step)

- CC-A. Every command must be copy-paste runnable from this file.
- CC-B. After any mass edit or rewrite pass, re-run the full "machine string audit" gate before marking the step green.
- CC-C. `data/`, `instances/`, and any `*.db` larger than the committed test fixtures must never appear in `git ls-files` of the prepared tree.
- CC-D. All changes to publishable files must be reviewed in the staging area before the root commit is created.
- CC-E. Any <100% result on a gate requires an immediate action plan entry in this file (or linked `_coverage_gaps.md` style note) before the next step.

---

## Workstream A — Publish Hygiene & Clean Repo Split

### A.0 — Pre-Execution Confirmation Gate (Current Step)

**Purpose:** Confirm the exact technical mechanism for producing the clean root of https://github.com/deesatzed/CAM_Grok.git.

**Decision required from user (reply with one):**

- **Option SAFE (recommended):** Fresh `git init` in a dedicated staging directory (`/tmp/cam_grok_staging` or equivalent) + explicit allow-list copy of only the files intended for the public repo. Produces a true root commit with zero parent history. Maximum safety for first public publish.
- **Option HISTORY:** Use `git subtree split` (or `git filter-repo` if installed) on a worktree to extract only the `codex-cam-methodology-impl` tree as new root, followed by aggressive path rewriting and blob pruning, then the same allow-list audit.

**Gate:** User has replied in writing with chosen option + any additional constraints. Do not create any new git repository or run filter commands until this gate is green.

**Current status:** GREEN — User selected **SAFE** option on 2026-05-29.

**Evidence:**
> use SAFE

Decision locked. Proceeding with fresh `git init` + explicit allow-list copy into a staging directory outside the existing workspace git tree. No filter-repo, no subtree split, no history surgery on the original checkout.

---

### A.1 — Non-Destructive Full Audit (Before Any Rewrite or Copy)

**Commands (run from current impl dir):**

```bash
# 1. Machine path string audit (must be zero in final tree)
grep -rI --include="*.md" --include="*.toml" --include="*.json" --include="*.py" --include="*.txt" \
  "/Volumes/\|/Users/\|WS4TBr\|o2satz\|/private/tmp" . 2>/dev/null | wc -l

# 2. Large binary / generated dir audit
du -sh data/ instances/ 2>/dev/null || echo "dirs not present"
find . -name "*.db" -o -name "*.db-wal" -o -name "*.db-shm" | grep -v "tests/fixtures" | head -20

# 3. Current git status snapshot
git status --porcelain --branch
git ls-files | wc -l
```

**Pass condition:** 
- The grep count is recorded (we will drive it to zero later).
- Large binaries and generated dirs are identified.
- No surprises in tracked files.

**Gate:** Full output of the three commands above is pasted into this checklist under "A.1 Evidence" with date. Do not proceed to A.2 until this gate is explicitly marked green.

**A.1 Evidence (2026-05-29)**

Command block executed from `/Volumes/WS4TB/CAM_grok_build/CAM_Codx/codex-cam-methodology-impl`:

```
=== A.1 AUDIT START ===
1. Machine path string count:
     514

2. Large binary / generated dirs:
 27Mdata/
 23Minstances/

./instances/misc/claw.db
./instances/go/claw.db
./instances/typescript/claw.db
./instances/rust/claw.db
./data/claw.db

3. Git status snapshot:
## feature/initial-impl...origin/feature/initial-impl [ahead 1]
 M meta/HANDOFF_2026-05-28.md
 D meta/NON_TECH_ASSESSMENT_2026-05-29.md
?? EXECUTION_CHECKLIST_PUBLISH_CAM_GROK.md
?? HANDOFF_2026-05-29.md
?? HANDOFF_LATEST.md
?? MITIGATION_AND_GAP_PLAN.md
?? data/
?? instances/

Tracked file count:
     151
=== A.1 AUDIT END ===
```

**Analysis:**
- 514 machine-specific string occurrences (must be driven to 0 for all files that will be copied into the new public root, excluding any explicitly archived historical baselines).
- Confirmed large generated corpus: 27MB `data/`, 23MB `instances/` containing 5 real `.db` files outside `tests/fixtures/`.
- Current tracked file count: 151.
- Dirty state matches prior handoff (uncommitted handoff artifacts + generated dirs).

**Gate status:** GREEN. Full raw output captured. Baseline established for later hygiene sweeps in the staging tree.

---

### A.1.5 — Final Allow-List Lock (Post-User Review)

**Date:** 2026-05-29

**User decision:** "1" (Approved as proposed)

The detailed allow-list presented in the review message is now **locked** with no modifications.

**Locked Allow-List Summary (what will be copied into the new CAM_Grok root):**

**Tier 1 — Must Include:**
- .gitignore (updated version)
- README.md, AGENTS.md, LICENSE, pyproject.toml
- src/claw_codex_mcp/ (full)
- tests/ (full, including approved fixtures)
- tools/ (full)
- migrations/
- prompts/
- baselines/ (only the files permitted by existing .gitignore logic)
- docs/ (will be cleaned during/after copy)
- build_specs.md, build_to_do_checklist.md, PRD.md
- IMPLEMENT.md
- MITIGATION_AND_GAP_PLAN.md, EXECUTION_CHECKLIST_PUBLISH_CAM_GROK.md

**New files to create in staging:**
- SETUP.md
- .grok/config.toml.example
- .mcp.json.example

**Tier 2 — Conditionally Include (with path cleaning):**
- meta/ (only HANDOFF_LATEST.md kept at root per proposal; rest considered for archive)
- PROGRESS.md, DEBUG_MATRIX.md, etc. (subject to cleaning)

**Tier 3 — Explicitly Excluded:**
- data/, instances/, .grok/ (live), .mcp.json (live), GOAL.md, claw_codex_mcp/ (root-level), all caches, __pycache__, .DS_Store, generated artifacts.

**Gate:** User replied "1". Allow-list locked. No further changes accepted without new explicit decision.

---

### A.2 — Create Staging Area + Initial Allow-List Copy (Mechanism-Dependent)

**If SAFE option chosen:**
- Create `/tmp/cam_grok_publish_YYYYMMDD` (or user-specified path outside any existing git tree).
- `git init` inside it.
- Explicitly copy only the files/directories approved for the public root (to be listed after A.1).
- Do **not** copy `.git`, `data/`, `instances/`, `__pycache__`, large binaries, or any file containing machine paths at copy time.

**If HISTORY option chosen:**
- Create a worktree or use `git subtree split -P codex-cam-methodology-impl -b cam-grok-clean`.
- Then run path-rewriting pass (exact sed/perl commands to be defined after A.1).
- Then prune.

**Gate (both options):** 
- New directory is a valid git repository with exactly one root commit or prepared tree.
- `git ls-files` in the staging area contains **zero** entries under `data/`, `instances/`, and **zero** machine-specific absolute paths (re-run the grep from A.1 inside the staging dir).
- `du -sh` of the staging dir is reasonable (under 50MB before any corpus is optionally added later).

**Evidence required:** Full `git ls-files | head -50` + the machine-string grep count (must be 0) + `du -sh .` from inside the staging dir.

---

### A.3 — Portablize Config Files (Templates + Documentation)

- Convert `.grok/config.toml` and `.mcp.json` into `config.toml.example` and `mcp.json.example` (or keep originals as examples and gitignore the live ones).
- Add clear "REPLACE THESE PATHS" markers using only `$HOME`, relative paths, or environment variables.
- Update README + new SETUP.md with the canonical first-run instructions.

**Gate:** 
- Live machine paths no longer exist in any `.toml` or `.json` that will be committed.
- `grok inspect --json` style documentation explains how a fresh user populates their own values.
- Re-run the global machine-string grep inside staging area → 0 hits in config files.

---

### A.4 — Final Machine-String & Binary Hygiene Sweep

Re-run the full A.1 audit commands against the prepared staging tree (not the original).

**Gate:** 
- Machine path grep count == 0 (excluding any files explicitly marked as historical baselines in `baselines/` or `docs/archive/`).
- No `data/`, `instances/`, or unapproved `*.db` appear in `git ls-files` of the staging repo.
- `.gitignore` in staging definitively covers the generated dirs and local DBs.

**Evidence:** Paste the exact command outputs that prove the counts are zero.

---

### A.5 — Pre-Commit Verification on Prepared Tree

From inside the staging directory:

```bash
python -m pip install -e ".[dev]" --quiet
python -m claw_codex_mcp --version
python -m ruff check .
pytest tests/codex_mcp/ -q
python tools/product_smoke.py
python tools/grok_controller_smoke.py --skip-headless
git diff --check
```

**Gate:** All of the above succeed with the same pass conditions as the current local tree (131 tests, PRODUCT SMOKE PASS, etc.). Any difference requires an action plan.

---

### A.6 — Create Root Commit + Final File List Approval

- Produce the final single root commit message that clearly states this is the initial publish of CAM_Grok extracted from the prior CAM_Codx work.
- Generate the exact list of files that will be in that commit (`git ls-files`).
- User must review and explicitly approve the file list in writing before the commit is created (or before tagging/pushing).

**Gate:** User approval of the final file list recorded here + the commit SHA of the root.

---

## Workstream D — Showpiece (Parallelizable after A.2)

D.1 — Define exact scenario for the v0.1 showpiece (decisions search + provenance + outcome in standalone mode, or rescue ladder if auth is healthy by then).
D.2 — Execute the scenario against the prepared staging tree (or after first push).
D.3 — Produce and commit the showpiece log + all artifacts under `docs/showpieces/`.
D.4 — Add reproduction instructions to SETUP.md.

**Gate for publish:** Showpiece log committed and the reproduction steps pass on a fresh clone of the prepared tree.

---

## Post A.6 — Pre-Push Final Gate (from MITIGATION_AND_GAP_PLAN.md)

All items in Section 5 of the main plan must be green on the tree that will become the root commit of CAM_Grok.

---

**Execution Notes**

- This checklist is the active tracker. Update it in place after every gate.
- When a gate fails, append an "Action Plan" subsection with root cause, mitigation, and re-validation command.
- Only mark a step `[x]` after the evidence for its gate is pasted and reviewed.

**Current active step:** A.0 — Awaiting user confirmation on history mechanism (SAFE fresh-init vs HISTORY).

Next action: User reply with chosen option for A.0.