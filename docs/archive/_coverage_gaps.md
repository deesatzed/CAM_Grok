# Coverage and Validation Gaps

This file records gates that were not satisfied during the 2026-05-20 Phase 7-10 resume. These entries are not waivers unless explicitly labeled as user-approved.

## 2026-05-20 - Preferred model gate blocked

- **Gate:** set the active preferred model to `x-ai/grok-build-0.1` only after local/provider verification.
- **Evidence:**
  - `codex debug models | rg 'x-ai/grok-build-0\.1|grok|x-ai'` returned no matches.
  - `grok --version` failed because no `grok` CLI is installed.
  - `codex exec --ephemeral --skip-git-repo-check -m x-ai/grok-build-0.1 "Reply with exactly: model-ok"` reached Codex and returned: `The 'x-ai/grok-build-0.1' model is not supported when using Codex with a ChatGPT account.`
- **Status:** blocked, no waiver.
- **Action plan:** sign in/configure a Codex provider/account that supports the exact `x-ai/grok-build-0.1` slug, then re-run model discovery and the one-turn `codex exec -m x-ai/grok-build-0.1` probe. Do not substitute another model without user approval.

## 2026-05-20 - Real Codex E2E gate blocked

- **Gate:** run a real Codex session through the workspace MCP config and prove the skill path invokes the four-tool MCP surface.
- **Evidence:** `CODEX_HOME=/Volumes/WS4TB/WS4TBr/CAM_Codx/.codex codex exec --ephemeral --skip-git-repo-check --json ...` failed before tool invocation with `refresh_token_reused` and `Provided authentication token is expired. Please try signing in again.`
- **Status:** blocked, no waiver.
- **Action plan:** refresh the workspace Codex authentication, then re-run the real Codex E2E transcript capture. The passing official MCP SDK subprocess tests are substitute evidence for server behavior only; they do not prove an actual Codex agent turn used the tools.

## 2026-05-20 - Lightness gate recovered

- **Gate:** the new four-tool MCP server must be materially lighter than the existing 17-tool MCP server under a matched workload. The PRD/build spec state a strict `<=0.25` ratio; `docs/_validation_gates.md` and the implementation checklist state `<=0.50`. The current run fails both thresholds.
- **Evidence:**
  - legacy baseline RSS: `62554112`
  - initial new MCP RSS before remediation: `94142464`
  - initial ratio: `1.505`
  - official MCP SDK server/stdio/types import diagnostic RSS: `91750400`
  - remediated new MCP RSS after raw stdio/lazy boot changes: `15433728`
  - remediated ratio: `0.246726`
- **Status:** passed locally.
- **Resolution:** the stdio entrypoint now speaks newline JSON-RPC directly and lazy-loads DB/bootstrap state on first MCP request. The integration tests still use the official MCP SDK client and call all four tools.

## 2026-05-20 - Fresh-clone standalone install gate not run

- **Gate:** verify standalone install from a clean checkout after final integration.
- **Evidence:** final integration is blocked by the model/provider gate and real Codex auth gate.
- **Status:** deferred, no waiver.
- **Action plan:** run the fresh-clone install after the exact model slug is available or a user-approved model decision is recorded, and after workspace Codex auth is refreshed.
