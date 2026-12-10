# Candidate Profile Snapshot

Use this as the compact maintained source of truth for Joseph Tseng's job-search targeting.

## Current Positioning

Joseph Tseng is a product-minded frontend engineer with a strong TypeScript/React professional foundation and project-level full-stack/backend evidence. Frontend Engineer and Senior Frontend Engineer are the first priority. Frontend-heavy Product Engineer and Full-stack Engineer roles are the preferred growth path, followed by AI Product Engineer roles where user-facing frontend/product work remains central. His strongest professional evidence is marketplace search and browse, CMS-driven product infrastructure, A/B-tested product improvements, GraphQL/API integration, production debugging, release quality, analytics, and practical AI workflow integration. Project work adds Node.js/Express and FastAPI/Pydantic service boundaries, SQLAlchemy/Alembic and PostgreSQL/Supabase persistence, authentication and authorization, transactional/idempotent writes, controlled data migration, versioned API contracts, containerized Cloud Run/Neon deployment, staged release/rollback practice, owner-safe semantic retrieval, a read-only tool assistant, consent-gated structured extraction, fail-closed RLS, CI retrieval evaluation, structured logs, and security-focused negative testing. TravelSplit is primarily frontend product-improvement evidence. JoPie and english-learning also show a gradual move into AI-related product work, still at project level and not a finished RAG tutor.

As of November 2026 he is a senior software engineer at Compal, working on fleet-management web tools for delivery robots. This is early-tenure professional evidence; Houzz remains the primary professional foundation.

Do not position him as a pure UI implementer, pure ML researcher, pure backend/platform engineer, or pure manual QA candidate unless the user explicitly requests that lane.

## Strongest Evidence

- Houzz software engineer from May 2022 to May 2026 across Marketplace, Lead Nurture, and 3D teams, as recorded in `resume-2026.md`.
- Built marketplace search, browse, navigation, CMS, event, and campaign experiences across desktop and mobile web.
- Delivered A/B-tested search/browse improvements; one mobile experiment trended positive with +5.8% orders and +2.5% GMV.
- Built Prismic/CMS-driven page infrastructure with content models, GraphQL schemas/resolvers, data transformations, routing, reusable slices, and frontend rendering.
- Shipped a contest/voting experience with about 21,000 unique visitors and 1,700 signed-in voting users.
- Integrated AI/3D-adjacent workflows, GraphQL services, frontend state/data flow, dimension parsing/transformation, and external AI services.
- Uses Amplitude, Redash, and Coralogix for product analysis, release monitoring, dashboards, and production debugging.
- Compal senior software engineer from November 2026 (start date 2026-11-09), recorded separately from Houzz. Early-tenure professional evidence; do not let it replace Houzz as the primary professional foundation.
- 2026-11-13 | Compal | Led a phased reorganization of a team architecture knowledge base, repaired relative links during the migration, and added a coding-agent skill so engineers can plan and run local setup from the documentation.
- 2026-11-20 | Compal | Changed charging-setting updates in a fleet-management web application so values persist only after confirmation, added an in-progress save state on the frontend, and kept compatibility with the previous behavior. Related tests passed; field verification was not done at the time of this change. Joseph confirmed on 2026-11-28 that the later charging-settings pull request was merged.
- 2026-11-22 | Compal | Compared frontend and backend implementations to clarify interface boundaries between a fleet-management service and a dispatch web application, updated architecture documents, and recorded specification-versus-implementation gaps for later team alignment.
- 2026-11-24 | Compal | Changed the same charging settings to stay in sync with an external robot fleet system through a persistent subscription, writing to the database only when values differ. Related tests passed. Joseph confirmed on 2026-11-28 that the pull request was merged. Production reconnect behavior remains unverified.
- Maintains JoPie (`expense-app`), a SvelteKit/TypeScript/Supabase expense PWA, with a Python/FastAPI/LangGraph semantic-entry service. Project implementation includes deterministic LLM-output validation and bounded clarification, caller-scoped transactional idempotency, versioned Gemini SSE with backpressure/deadlines, uncertain-write status recovery, and Python/TypeScript contract parity. The 2026-10-14 record reports 187 backend tests and 38 browser scenarios at root and subpath; these historical synthetic/local checks were not rerun for the 2026-10-15 reference update and do not establish real-model quality, hosted reliability, or professional backend service ownership. See [project evidence and limits](github-project-signals.md#expense-app-semantic-entry-evidence-reviewed-2026-10-15). Existing OAuth, shared expenses, and monthly caching remain part of the product. As of 2026-10-30 (v3), receipt-image analysis is merged into the semantic-entry service with signed-URL uploads, editable per-line-item drafts, batch persistence, and pending-write recovery; Joseph reports it is deployed for personal use only, and hosted reliability remains unverified. The project has been progressing into AI-related product work: receipt-image analysis, tool calling (including reuse of the last split), an AI chat page with conversation resume and a 24-hour local history panel, and improved AI-assisted text entry (date parsing and unit-price splitting, PR #100, 2026-12-01), alongside a CSS liquid-glass pill tab bar. Production deploy of this later work is unconfirmed. See [the December project review](github-project-signals.md#expense-app-ai-chat-ui-shell-and-text-entry-fixes-reviewed-2026-12-02).
- Maintains TravelSplit, a Next.js/React/TypeScript travel and shared-expense frontend. Recent work is primarily frontend product improvement: expense-entry and settlement UX, a categorized todo UI with local-first client sync, and expense editing with client-side caching and conflict handling. A companion serverless API supports the app; treat that backend as supporting context, not the main evidence, and not as production service ownership. Frontend and backend deploys of the November-December work are unconfirmed. Resource-oriented route design, caller-to-request binding, partial-failure recovery, automated tests, dependency completeness, and deployment operations remain improvement areas. See [the December project review](github-project-signals.md#travelsplit-todos-editable-expenses-and-settlement-reviewed-2026-12-02).
- Implemented a Python/Pydantic receipt-extraction service in `google-ai-gcf` with a canonical schema, Gemini structured responses, a versioned normalized result contract, JWT-derived GCS ownership checks, file and metadata limits, prompt-injection trust boundaries, sanitized failure handling, and 97 tests across the latest documented hardening pass. Joseph reported on 2026-10-30 that this capability is now integrated into JoPie rather than a separate project.
- Maintains `english-learning`, a deployed personal SvelteKit/Svelte 5 and FastAPI/PostgreSQL multilingual review product. It implements one owner-scoped English/Japanese domain, server-verified Google identity, deterministic reads, transactional/idempotent review writes, controlled CSV validation/import/reconciliation, typed frontend review and bilingual management flows, containerized Cloud Run/Neon releases, and owner-safe semantic retrieval. Epic #78, closed as completed on 2026-11-10, adds an at-most-3-step read-only assistant and SSE chat, stateless structured card extraction, consent before Vertex with embedding deletion on withdrawal, fail-closed transaction-scoped RLS, a CI retrieval eval gate, structured request-correlated logs, and rerunnable model evaluations. See [the dated merges, results, and limits](github-project-signals.md#english-learning-epic-78-mainline-evidence-updated-2026-11-10). Operator-reported evidence covers authenticated reads, controlled write/replay, candidate promotion, schema-compatible rollback, provider-backed retrieval smoke, and the newer production API deployment and migration 0008 confirmed by the maintainer on 2026-11-10. Deterministic tests cover isolation and failure boundaries; the CI synthetic retrieval eval protects the SQL/index/distance path, not embedding-model quality. In the #78 flow, the assistant does not write data or store conversations, and extraction is separate. Routing was evaluated and should not be wired in. Re-consent does not automatically backfill skipped embeddings, and withdrawal cannot recall content already sent to Google. Keep the boundary explicit: alerts, restored-data reconciliation, independent IAM/role artifacts, sustained observability/on-call ownership, Neon pooled latency, and production-scale query plans remain incomplete or unverified; `import_items` has no `owner_id`. Retrieval was evaluated on a small single-user corpus and frozen set with an iterate decision (no-answer queries still return unrelated cards), so describe it as semantic retrieval, the retrieval half of RAG, not a finished RAG tutor. #62-#65 and idea issues #76/#77 remain open, not implemented evidence. This is a gradual move into AI-related product work: semantic search as the retrieval part of RAG, a tool assistant, structured extraction, and later a no-write proposal tool with an explicit confirmation flow, plus app-issued session tokens. It is still not a finished RAG tutor. PWA v1 (PRs #121/#122, merged 2026-11-18) keeps users signed in when a network refresh fails and adds a manual update prompt and cache kill switch. Pages deployment and manual PWA checks are unconfirmed. Contextual example cards (#123) closed 2026-12-06 after PRs #124-#131 (cached, quota-limited, consent-gated review dialogues with a strict server-side validator and signed-in wiring). Later merges added `dialogue-v2`/`dialogue-v3` (dropped generated translation; optional unverified model-returned film/TV credit in PRs #145/#146), OIDC redirect sign-in (PR #139, 2026-12-04), and review-card UX updates (PRs #133/#135/#141/#142); hosted dialogue quality, credit accuracy, and post-merge production appearance remain unverified. Open issues #147 and #148 are approved `ai-ready` specs as of 2026-12-07 and are planned only, not shipped work. See [the 2026-12-02 review](github-project-signals.md#english-learning-pwa-v1-and-later-updates-reviewed-2026-12-02) and [the 2026-12-08 review](github-project-signals.md#english-learning-dialogue-cards-oidc-login-and-later-updates-reviewed-2026-12-08).
- Earlier experience includes React/Next.js/TypeScript web apps, API integration, PostgreSQL changes, GitHub-based CI/CD/GitOps, firmware, C/C++/C#, validation, and production application tooling.

## Current Full-stack Targeting Boundary

- Keep frontend roles first in search coverage, shortlist tie-breaks, and application priority because they have the strongest professional evidence and interview probability.
- Consider frontend-heavy and product-oriented full-stack roles now when React/TypeScript, user-facing product ownership, API integration, authentication, relational data, testing, and production debugging are central.
- Treat roles as stronger matches when backend work is feature-level and can be supported by the existing Node.js/Express, Python/Pydantic, Supabase/PostgreSQL, Google identity, and API-contract projects.
- Treat backend-heavy roles as `Practice` or `Skip` when they require established professional ownership of distributed services, high-scale backend architecture, on-call operations, Kubernetes, networking, or infrastructure platforms.
- Never count a planned `english-learning` milestone as evidence. Promote it only after the repository evidence ledger records implementation and relevant local, CI, or deployed verification.
- General portfolio (2026-10-31, user decisions): a short PDF with Houzz search and CMS work first, then JoPie (expense-app) and English Learning, then other work and an AI-assisted workflow note. Contact is the Gmail address and GitHub only. Label personal projects as personal and operator-reported where applicable. Do not mention my-actions-runner, google-api-gcf, or the Google Sheets import for English Learning, and mention wedding-table-service only briefly. For this portfolio the user allows the Houzz experiment and campaign numbers (+5.8% orders, +2.5% GMV, about 21,000 visitors, about 1,700 voting users); keep them out of other documents unless necessary.

## Recent Assessed Practice

Use these completed sessions as interview-readiness evidence, not as professional experience:

- PostgreSQL schema tradeoffs (2026-07-16): the initial answer was `Weak / risky`; Joseph understood normalization, foreign keys, snapshots, and JSONB flexibility but needed more precise entity mapping, database invariants, concurrency, and explicit tradeoffs.
- API contract and full-stack error handling (2026-07-17): `Strong` on database-arbitrated idempotency and the external-provider failure window; `Acceptable but incomplete` on initial contract semantics, continuous job recovery, retry policy, state machines, and observability.
- RLS, AI structured output, and async recovery (week of 2026-07-26): demonstrated sound trust-boundary instincts, human review, tenant-sensitive authorization, durable job state, and provider idempotency. Remaining practice areas were old/new row precision, lease fencing, partial-failure recovery, bounded retry, and operational signals.
- Transactional concurrency (week of 2026-08-02): correctly combined idempotency, business uniqueness, database arbitration, and a short transaction for limited inventory. Remaining practice areas were lock granularity, invariant-first explanation, ambiguous commit recovery, and avoiding unnecessary async architecture.

Current calibration: project-level backend feature owner with assessed API/system-design practice and an operator-verified personal-service deployment/release rehearsal. This is sufficient to pursue frontend-heavy and product-oriented full-stack roles when backend ownership is feature-level. It also supports selective product-facing roles that expect containerization, migration, and staged-release judgment. Do not present Joseph as a professional production service/system owner. Structured request-correlated logs now exist in the personal project, but alerts are still missing; production observability beyond those logs, incident response, scaling, database-role verification, and sustained on-call ownership remain less evidenced.

## Interview Readiness Focus

Use `interview-readiness-priorities.md` as the canonical source for preparation priorities. As of
2026-12-08, follow the dated career-direction plan in `interview-readiness-priorities.md` and
`career-targeting.md` (Houzz interview story first, then `english-learning` and `expense-app`
proof-building, then the TravelSplit measured frontend case study, with practice in parallel); do not
treat planned work as evidence. The measured frontend architecture/performance case study connects to
product-oriented system design and the ability to explain and verify AI-assisted changes. Prioritize
timed DSA when an algorithm screen is a current preparation goal. TypeScript is a familiarity default;
Joseph's language choice or a supplied interview constraint takes precedence. Backend, cloud, and AI
work should deepen existing projects where a measured requirement or target role justifies it.

## Evidence Calibration

Use these levels when scoring jobs, writing fit notes, assessing readiness, or tailoring application materials:

1. **Demonstrated professionally:** Supported by shipped work, production ownership, measurable outcomes, or direct collaboration described in the resume.
2. **Implemented in a project:** Supported by repository code, project documentation, or a working artifact, but do not present it as production-scale professional ownership.
3. **Assessed in practice:** Supported by a completed interview drill or coaching session with a recorded evaluation of Joseph's own answer. Use it as readiness evidence, not work-experience evidence.
4. **Preparation material only:** Covered by a rubric, model answer, or uncompleted drill. Use it to recommend practice; do not increase fit or readiness because the material exists.

The files under `references/engineering-interview-drills/` are preparation material unless a session result records Joseph's performance. Do not infer that Joseph can defend every strong-answer signal merely because the repository contains the rubric.

## Preferred Market Position

Primary:
- Senior Frontend Engineer for complex product frontend, architecture, experimentation, performance, accessibility, design systems, realtime workflows, data visualization, or AI interfaces
- Frontend Platform Engineer / Web Platform UI Engineer
- Product Engineer when React/TypeScript and user-facing product-web ownership remain central

Secondary:
- Full-stack Product Engineer / Frontend-heavy Full-stack Engineer
- AI Product Engineer / LLM Application Engineer when user-facing frontend and product workflows remain central
- Developer Productivity Engineer / Developer Experience Engineer when frontend tooling, automation, internal workflows, or coding-agent workflows are central
- Forward Deployed Engineer / Solutions Engineer when hands-on implementation, integration, and product engineering are central

Lower priority:
- Pure backend/platform/infra unless product-facing and realistic for backend feature ownership.
- Pure ML research, model training, or deep ML infrastructure roles.
- Pure manual QA or repetitive validation roles.
- Semiconductor or hardware-adjacent roles without a meaningful software/application/product bridge.
