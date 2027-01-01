# Reference Memory

`references/` is the repo's shared source-of-truth layer. Skills read these files at runtime so personal context can stay current without copying it into every `SKILL.md`.

Use `managing-shared-references` for source updates and coordinated consumer changes. New material needs topic-based routing in relevant skills; renames need direct and indirect consumer paths updated. Preserve shared-directory symlinks and evidence limits. Missing source material remains pending without adding routes to nonexistent files.

## Current Reference Files

- `candidate-profile.md`: compact candidate profile, positioning, evidence calibration, and interview/job-search assumptions.
- `career-targeting.md`: target role families, priorities, and screening logic.
- `github-project-signals.md`: project evidence that can support job matching, resume tailoring, and interview prompts. Its dated JoPie semantic-entry sections (2026-10-15 and the 2026-10-30 v3 receipt/draft/pending-recovery update) are the canonical detailed source for Python/LangGraph, transactional idempotency, SSE/recovery, historical verification, and hosted/model limits. The dated english-learning epic #78 mainline section (updated 2026-11-10) is the canonical detailed source for the personal-project read-only assistant, structured extraction, consent, fail-closed RLS, CI retrieval eval, structured logs, and remaining limits. The sections reviewed 2026-12-02 cover english-learning and expense-app as a gradual move into AI-related product work (PWA v1 and later updates; AI chat, UI shell, and text-entry fixes) and TravelSplit as primarily frontend product improvement (todos, editable expenses, and settlement UX). The 2026-12-08 section is the canonical dated ledger for english-learning #123 dialogue cards, #139 OIDC redirect, #145/#146 credit, and open #147/#148 as of that date; the 2026-12-10 section supersedes it for #147 (closed, PRs #151/#152) and records the #150 MCP layer 1 PRs #153/#154 and planned #155. The expense-app section reviewed 2026-12-10 records optional, default-off Cloudflare AI Gateway routing (#107) and the validation-feedback retry (#109, closing #102), with planned #103/#105/#106/#108 and unverified hosted and backend-deploy status. The 2026-12-17 english-learning section supersedes the 2026-12-10 planned status of #155, MCP layer 3, and #148, records PRs #156-#164 with deployment status, and adds english-learning decision summaries kept separate from completed-work evidence. The 2026-12-17 expense-app section records System One text-entry pre-routing (#111, fix #112), the failed-check route log (#121), conversation idle reset and JSON export (#114), the all-options and category-only HMAC resume token (#122, #118), the schema-mismatch retry (#123, #108), and multi-expense text drafts (#124, #106), with backend deploy runs through `296e79a`, planned #117/#119/#120/#116/#105, and this week's decision summaries; it supersedes the planned status of #103/#106/#108. Its 2026-12-10 expense-app section also has a "Decision summaries (trade-offs)" subsection recording dated expense-app decisions as options considered, choice, and reason, kept separate from completed-work evidence and planned items. Profile and resume contain compact summaries. The 2026-12-22 expense-app W51 follow-up section adds opt-in Langfuse tracing (PR #127, closes #125, merged 2026-12-21, backend not deployed), W51 review notes on review-before-save and the quantification gap, and planned Langfuse work in #126/#128/#129. The 2026-12-24 english-learning section supersedes the 2026-12-17 planned status of #165 MCP layer 2 and MCP layer 4, records PRs #166, #167, #169-#172, and #174 with deployment status (PR #172 production API deployment, live external client OAuth login, and real-device #173 checks unverified), and adds english-learning decision summaries. The 2026-12-24 expense-app section records merged PRs #130, #131, #133, #135, and #136, Pages and Cloud Run deployments through `3b54476` (including backend PR #127), and the limits of the owner-observed traces. It supersedes the planned status of #126/#128 and keeps conversation capture (#134) and the eval loop (#129) planned only. The 2026-12-28 expense-app section records the shared backend deterministic clarification layer extended to scheduled-expense entry (Issue #141 / PR #142, merged, head `5ef9fd4`), its review edge cases, and its clarification-architecture decision summary, with the live Gemini multi-turn button flow unverified; it also notes an exploratory JoPie model-selection evaluation with no model switch and local Codex MCP OAuth setup for english-learning with live tool calls unverified. The 2026-12-25 expense-app section records PR #137 (closes #134, merged 2026-12-24, deployed with `LANGFUSE_LOG_IO=true`, owner saw I/O on 2026-12-25), supersedes the planned status of #134, and keeps #129 (now a `[spec]` with `ai-ready` and owner decisions on trigger, baseline, and advisory mode) planned only. 2027-01-01 的 expense-app 週報涵蓋 Langfuse 評測、排程記帳、主圖整併、MCP 唯讀查詢與草稿權限，並區分部署、實測與待辦。 The 2027-01-01 TravelSplit section records the centered calculator dialog (PR #99, closes #98), its design decisions, and successful Pages deployment with the production flow unverified.
- `interview-readiness-priorities.md`: canonical ordered training priorities, proof targets, cadence, and evidence gates.
- `interview-practice-log.md`: dated assessments of completed quizzes. Read recent entry headers for rotation and selected entries for follow-up.
- `job-search-sources.md`: canonical job-search trackers and source links.
- `linkedin-filters.md`: reusable LinkedIn filter notes.
- `linkedin-query-strategy.md`: expanded query inventory and search strategy.
- `resume-2026.md`: current resume source used for scoring, tailoring, and coaching.
- `engineering-interview-drills/`: targeted interview drill references for backend and AI-product topics.

## What Belongs Here

- Durable facts that multiple skills should reuse.
- Personal profile, resume, project, and career-targeting context.
- Job-search source locations and stable search strategy.
- Drill material that supports repeatable interview practice.

## What Does Not Belong Here

- One-off job descriptions unless they become reusable examples.
- Temporary search results that belong in a spreadsheet or task report.
- Private credentials, cookies, session data, or secret URLs.
- Agent scratch notes that have no future operational value.

## Privacy Rule

Treat reference files as sensitive. Do not quote more private detail than needed in final responses, and do not copy private reference content into public-facing skill instructions unless the user explicitly wants that behavior.
