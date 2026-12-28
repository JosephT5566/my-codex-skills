# Chun Lin Tseng

josephtseng-tw.com | LinkedIn: linkedin.com/in/joseph-tseng-50ba36136 | GitHub: github.com/JosephT5566  
chunlinjoseph@gmail.com | 0928-746-335

## Summary

Software Engineer focused on frontend and full-stack product development, with experience building marketplace search, CMS-driven page platforms, experimentation workflows, real-time operational tools, developer automation, and validated AI application services. Strong in TypeScript, React, Next.js, SvelteKit, GraphQL, Firebase, Supabase, frontend architecture, and project-level Python/Pydantic backend development. Personal projects add frontend product improvement and a gradual move into AI-related product features, including AI-assisted expense entry and a review assistant with semantic search as the retrieval part of RAG.

At Houzz, delivered search and browse improvements, Prismic-powered landing and event pages, GraphQL schema/resolver work, A/B-tested product changes, and frontend integrations across Marketplace, Lead Nurture, and 3D teams. Comfortable working through ambiguous product requirements with PM, design, backend, platform, personalization, and data stakeholders. Also experienced in large production codebases, tracing issues across frontend flows, API integrations, feature switches, logs, and analytics tools.

Currently a senior software engineer at Compal, working on a fleet-management web application for delivery robots.

## Technical Skills

- **Languages:** TypeScript, JavaScript, Python, HTML, CSS, SQL, C, C#
- **Frontend:** React, Next.js, SvelteKit, Tailwind CSS, responsive web development, PWA development, frontend state management, frontend architecture
- **Backend / Data:** GraphQL schema and resolvers, Pydantic, versioned API contracts, Firebase Authentication, Firestore, Supabase, PostgreSQL, API integration, row-level security, serverless function integration
- **Product / Platform:** Prismic CMS, Amplitude, Redash, Coralogix, Jira, feature switches, A/B testing, QA planning, bug bash coordination
- **Cloud / Tooling:** GitHub Actions, self-hosted runners, GitHub Pages, Firebase Hosting, GCP, Cloudflare Workers, CI/CD, Kubernetes collaboration, Codex CLI, AI API integration

## Professional Experience

### Senior Software Engineer

**Compal** | Nov 2026 - Present

- Reorganized a team architecture knowledge base in phases, repaired relative links during the migration, and added a coding-agent skill so engineers can plan and run local setup from the documentation.
- Compared frontend and backend implementations to clarify interface boundaries between a fleet-management service and a dispatch web application, then updated architecture documents and recorded specification-versus-implementation gaps for team alignment.
- Redesigned how charging settings are saved in a fleet-management web application: persist only after confirmation, keep a live subscription in sync with the database when values change, and preserve backward compatibility. Related tests passed and the change was merged; production reconnect behavior remains unverified.
- Reviewed and stabilized a WebSocket-based exclusive remote-control lock: fixed disconnect-marking retry, concurrent disconnect and re-acquire races, and recovery after prolonged outages while keeping the original grace window, and isolated single-connection session errors so one failing connection does not interrupt checks of others. Regression and integration tests passed; review and field verification were pending at the time of record.
- Consolidated cross-team deployment handover documentation into structured development, deployment, and operations runbooks, and designed a single-branch, profile-based container bundling architecture for multi-deployment offline releases that keeps secrets out of frontend build-time variables (design stage; migration and field validation unverified).
- Conducted four code reviews of a control-panel frontend and identified account-switch race conditions and a stale-connection confirmation bug, recommending fixes before merge.

Reference note for tailoring: Compal bullets are early-tenure (started 2026-11-09) and must stay separate from Houzz. The charging-settings change was merged; production reconnect behavior remains unverified. Do not add customer, hospital, or internal system names. Select relevant bullets; omit this internal note from exported resumes.

### Software Engineer

**Houzz** | May 2022 - May 2026  
Teams: Marketplace, Lead Nurture, 3D

- Owned CMS-driven page platform work using Prismic, including content and data modeling, GraphQL schema and resolver implementation, and frontend rendering for reusable landing page and event page patterns.
- Delivered marketplace search and browse UX improvements across desktop and mobile web, including search dropdown recommendation pills, filter/navigation updates, and mobile search layout improvements; one experiment trended positive with +5.8% orders and +2.5% GMV. (We should not mention the detail value directly unless it's necessary)
- Implemented campaign and CMS-driven experiences, including an event/contest page that reached around 21,000 unique visitors and drove around 1,700 signed-in voting users. (We should not mention the detail value directly unless it's necessary)
- Planned frontend architecture for new product features by researching existing code paths, integrating with frontend stores, creating reusable methods, and reducing impact on legacy behavior.
- Investigated issues in a large production codebase by tracing frontend flows, API dependencies, feature switches, logs, and product metrics to identify root causes and ship safe fixes.
- Collaborated with PMs, designers, backend/platform engineers, personalization engineers, and data stakeholders to clarify requirements, write design docs, break work into Jira tickets, coordinate releases, and deliver projects on schedule.
- Supported 3D workflow feature development from the frontend side by integrating new feature behavior into the existing codebase, managing required frontend data flow, and coordinating with engineers responsible for Three.js rendering.
- Improved delivery quality through feature switches, QA guides, bug bash organization, code reviews, debugging, and release monitoring with tools such as Coralogix, Amplitude, and Redash.

### Frontend Engineer

**Chung Yung Consultant Company, Taipei** | Aug 2020 - May 2022

- Built responsive web applications using React, Next.js, TypeScript, HTML, and CSS, while also supporting UI design collaboration and backend/API integration.
- Implemented membership website features including login/logout flows, data fetching, form-driven interfaces, and responsive layouts.
- Used XState to structure authentication flow and frontend state transitions, improving maintainability for user-facing membership features.
- Supported backend maintenance and database changes, including API integration and PostgreSQL table updates.
- Launched CI/CD and GitOps-based deployment workflows using GitHub and cloud infrastructure.

### Additional Engineering Experience

**Firmware Engineer, Foxconn, Hsinchu** | Sep 2018 - Mar 2020  
**Application Engineer, Mega Design Tech / Memoright Tech, Hsinchu** | Oct 2016 - Sep 2018

- Developed and maintained embedded firmware, memory controller testing patterns, and production application tooling using C, C++, and C#.
- Established unit tests for driver development using Ceedling, improving test coverage and development reliability.

## Selected Projects

### AI Receipt Extraction Service

**Tech:** Python, Pydantic v2, Google Cloud Functions, Gemini, Google Cloud Storage, JWT authentication

- Built a canonical constrained receipt schema, Gemini structured-response integration, and a versioned normalized result contract that keeps provider output behind an application-owned validation boundary.
- Enforced JWT-derived GCS object ownership plus MIME, file-size, generation, and magic-byte checks before downloads or model calls; separated untrusted receipt content from server-owned prompts, schemas, models, and tool configuration.
- Added sanitized error domains and negative-path short-circuit tests for cross-user access, invalid model output, prompt injection, and configuration injection; the documented hardening pass reached 97 tests.

### Wedding Guest Seating and Check-In Service

**Tech:** Next.js, React, TypeScript, Firebase Authentication, Firestore, Tailwind CSS, Firebase Hosting

- Built a responsive, real-time wedding operations app for guest lookup, table visualization, check-in/check-out tracking, and guest-list updates across mobile and desktop.
- Implemented Google Sign-In plus email-allowlisted write access, backed by Firestore security rules that allow public seat lookup while restricting check-in and guest-management changes.
- Designed fuzzy guest search, transactional guest creation, capacity validation, and dry-run-first migration scripts to move existing Firestore records to a guest-keyed data model without losing check-in state.

### Codex Workflow Automation Runner

**Tech:** GitHub Actions, self-hosted runner, Codex CLI, Bash, Chrome integration, Google Drive

- Built four manually triggered or scheduled GitHub Actions workflows for repository tasks, weekday LinkedIn job searches, job-description fit scoring, and tailored resume generation.
- Automated a multi-step resume pipeline that validates job URLs, invokes reusable Codex skills, exports ATS-friendly Markdown to PDF, uploads verified output to dated Google Drive folders, and retains workflow artifacts for diagnosis.
- Added runner prerequisite checks, timeouts, concurrency controls, least-privilege repository permissions, prompt-boundary guidance for untrusted job pages, and patch/result artifacts without automatically pushing generated changes.

### Personal Expense Tracking PWA

**Tech:** Svelte 5, SvelteKit, TypeScript, Python, FastAPI, LangGraph, Gemini, Supabase/PostgreSQL, SSE, Playwright, Docker, Tailwind CSS, IndexedDB, GitHub Actions, GitHub Pages

- Built a mobile-first expense tracking PWA supporting personal expenses and household shared expenses.
- Designed a static-first architecture using SvelteKit and GitHub Pages, with Supabase as the backend service.
- Implemented Google OAuth authentication and row-level secured Supabase data access.
- Added IndexedDB-based monthly caching to reduce redundant API requests and improve navigation performance.
- Designed normalized expense-sharing data models and monthly balance aggregation flows.
- Added data-visualization and timezone-correct reporting: a six-month spending trend chart, category color coding, and Taipei-timezone monthly grouping for shared balances.
- Built a CI/CD pipeline with GitHub Actions for automated deployment and preview validation.
- Integrated AI receipt-image analysis into the semantic-entry service (v3), replacing the earlier separate receipt flow; deployed for personal use (single user, reported by Joseph 2026-10-30).
- Built a Python/FastAPI/LangGraph semantic-entry workflow with structured Gemini extraction, deterministic expense validation, and bounded clarification before automatic persistence.
- Implemented caller-scoped transactional request idempotency with payload hashes and row locking, plus status recovery for uncertain writes.
- Added backward-compatible SSE streaming across Python and Svelte/TypeScript, including incremental Unicode decoding, bounded buffering, deadlines, and stale-response isolation.
- Added receipt-image entry with signed-URL uploads, a multimodal Gemini provider, per-line-item editable drafts, and batch persistence through a transactional idempotent SQL RPC under a versioned contract.
- Built pending-write recovery for uncertain AI writes with an account-scoped pending list, status lookup, same-id retry, and explicit timeouts.
- Extended AI-assisted expense entry with tool calling, including reuse of the last split, and an AI chat page with conversation resume and a 24-hour history panel, plus a CSS liquid-glass pill tab bar.
- Improved AI-assisted text entry with month-day date parsing and unit-price splitting, with the backend computing the total (merged 2026-12-01).
- Added a single bounded model retry that feeds structured validation errors back to the model on fixable text-entry failures, with a streamed correction event shown as a separate correction block in the UI (merged 2026-12-10).
- Added optional Cloudflare AI Gateway routing for AI text-entry model calls, off by default with fail-closed configuration and no automatic fallback (merged 2026-12-10; not yet enabled).
- Added optional pre-routing of AI text entry through smaller Cloudflare Workers AI models, with confidence thresholds, deterministic checks, and fallback to Gemini (merged 2026-12-14).
- Returned all clarification options in one response, and let a category-only follow-up be answered without another model call by carrying the validated partial result in an HMAC-signed token (merged 2026-12-16).
- Extended the validation-feedback retry to schema-mismatched model extractions, and let one sentence with several expenses produce multiple editable drafts confirmed before saving (merged 2026-12-16).
- Extended the shared backend deterministic clarification layer so scheduled-expense entry asks for one missing field per turn with backend-generated option buttons, deterministic answer fill-in, and history trust checks (PR #142, merged 2026-12-27; live multi-turn model flow unverified).

Reference note for tailoring: the standalone `AI Receipt Extraction Service` project above is now merged into this project (2026-10-30); for a short resume, present them as one Expense App project and keep the hardening details attributed to the receipt service. These additions are project implementation evidence and show a gradual move into AI-related product work (AI-assisted entry, tool calling, AI chat, and receipt extraction). Historical verification and remaining hosted/model gaps are recorded in [project signals](github-project-signals.md#expense-app-semantic-entry-evidence-reviewed-2026-10-15). Production deploy of the November-December chat, UI, and text-entry work is unconfirmed. See [the December project review](github-project-signals.md#expense-app-ai-chat-ui-shell-and-text-entry-fixes-reviewed-2026-12-02) and [the 2026-12-10 review](github-project-signals.md#expense-app-ai-gateway-routing-and-validation-feedback-retry-reviewed-2026-12-10-master-3a90589) for the 2026-12-10 AI Gateway and validation-retry merges: the gateway is not enabled, hosted gateway behavior is unverified, and the manual backend Cloud Run deploy last ran successfully on 2026-12-01. Update 2026-12-17: the backend was redeployed several times from 2026-12-14, most recently `296e79a` on 2026-12-16, and the gateway variables were set on 2026-12-14; hosted behavior remains unverified. See [the 2026-12-17 review](github-project-signals.md#expense-app-system-one-routing-category-question-schema-retry-and-multi-expense-drafts-reviewed-2026-12-17-master-296e79a). From 2026-12-21 to 2026-12-23, opt-in Langfuse tracing, feedback scores, AI chat guidance, desktop daily-card navigation, and scheduled-expense refresh merged and were deployed. The owner saw metadata-only traces, but hosted correlation, scores, guidance, and multi-device refresh remain unverified (see [the 2026-12-24 review](github-project-signals.md#expense-app-langfuse-observability-ai-chat-guidance-and-daily-card-and-scheduled-expense-sync-reviewed-2026-12-24-master-3b54476)). Do not turn fixture results into model-accuracy, latency, cost-saving, production-scale, or professional operations claims. Select the relevant bullets for each application; omit this internal note from exported resumes.

### English Learning App (Personal, Deployed Project)

**Tech:** SvelteKit, Svelte 5, FastAPI, PostgreSQL, pgvector, Alembic, Vertex AI/Gemini, SSE, Cloud Run, Neon, GitHub Actions

- Built a multilingual review product with owner-scoped APIs, controlled data migration, transactional/idempotent review writes, and staged release/rollback workflows.
- Implemented owner-safe semantic search for the retrieval part of RAG, an at-most-3-step read-only tool assistant with SSE chat, and separate server-side structured card extraction.
- Later work added a no-write card-proposal tool and an explicit confirmation flow, continuing a move into AI-related product features without building a finished RAG tutor.
- Added consent checks before Vertex, embedding deletion on withdrawal, and fail-closed PostgreSQL RLS with transaction-scoped user identity; production API deployment and migration 0008 are operator-reported, confirmed by the maintainer on 2026-11-10.
- Added a CI offline retrieval eval gate for SQL/index/distance regressions and structured assistant/extraction logs correlated by request ID.
- Added an installable PWA that preserves login when network refresh fails, with a manual update prompt and a cache kill switch (merged 2026-11-18).
- Signed-in review now loads cached, quota-limited, consent-gated model dialogue/sentence scenes with a strict server-side validator and example fallback (issue #123, merged 2026-12-02 to 2026-12-04). Later updates dropped generated translation, added optional model-returned film/TV credit (accuracy unverified), and replaced Google Identity Services with an OIDC redirect sign-in (2026-12-04).
- Added request-correlated assistant debug details (result codes, counts, step traces in API/SSE responses plus a UI panel, excluding user content; PRs #151/#152, merged 2026-12-08) and wrapped the assistant's three read-only tools as an owner-scoped MCP server behind the existing token auth and PostgreSQL RLS, served at a local authenticated `/mcp` endpoint with HTTP-level security tests (PRs #153/#154, merged 2026-12-09). Local-endpoint scope only: not externally exposed or deployed, no external client usage is recorded.
- Added per-user token-bucket rate limits and a consent-gated per-user query embedding cache shared by REST search, the in-app assistant, and `/mcp` (PRs #156/#157, merged 2026-12-14 to 2026-12-15); let MCP clients propose cards as server-stored pending proposals that the user reviews and confirms in an in-app inbox through the existing idempotent bulk card endpoint (PRs #160-#163, merged 2026-12-16 to 2026-12-17); and fixed a clarification flow that leaked its final-turn instruction, with adversarial regression tests (PR #164, merged 2026-12-17). Merged scope only: production API promotion and smoke for these merges are unverified, and `/mcp` is not exposed to external clients.
- Added env-configured Host/Origin allowlists for external MCP clients (PR #167, merged 2026-12-22) and a built-in OAuth 2.1 authorization server for `/mcp`: constrained dynamic client registration, authorization code with PKCE S256, RFC 8707 resource binding, refresh-token rotation with reuse detection, `mcp:read`/`mcp:propose` scopes, a consent page reusing Google sign-in, and an owner-scoped connected-clients page with revocation (PRs #169-#172, merged 2026-12-23 to 2026-12-24). Merged scope only: live external MCP client login is unverified, and PR #172 production API deployment is unverified.
- Reworked the mobile web layout into a fixed App Shell with a single scroll container, a fixed background layer, a hamburger drawer, and a floating bottom navigation (PR #174, merged 2026-12-24); real iOS/Android device behavior is unverified.

Reference note for tailoring: these are personal-project implementation claims, not professional service ownership. See [project signals](github-project-signals.md#english-learning-epic-78-mainline-evidence-updated-2026-11-10), [the 2026-12-24 review](github-project-signals.md#english-learning-mcp-external-access-oauth-21-and-app-shell-navigation-reviewed-2026-12-24-main-820200e), [the 2026-12-17 review](github-project-signals.md#english-learning-rate-limits-embedding-cache-mcp-pending-card-proposals-and-clarification-fix-reviewed-2026-12-17-main-78a1552), [the 2026-12-10 review](github-project-signals.md#english-learning-assistant-debug-details-and-read-only-mcp-server-reviewed-2026-12-10-main-49524f6), [the 2026-12-02 review](github-project-signals.md#english-learning-pwa-v1-and-later-updates-reviewed-2026-12-02), and [the 2026-12-08 review](github-project-signals.md#english-learning-dialogue-cards-oidc-login-and-later-updates-reviewed-2026-12-08) for dated merges, evaluation limits, the frozen retrieval iterate decision, consent/RLS gaps, and unverified production behavior. This is not a finished RAG tutor; routing is not wired in and alerts are not implemented. PWA v1 Pages deployment and manual checks are unconfirmed. Keep resume wording for AI experience honest and in-progress until the 2026-12-08 planned english-learning and expense-app proofs ship (MCP layer 1 and debug details are merged locally; rate limiting and MCP layer 3 pending proposals are merged as of 2026-12-17 but not production-verified; external MCP access, MCP OAuth, Langfuse, evals, and expense-app pending-confirm are not); do not upgrade dialogue/credit quality or hosted reliability from this merge list. Select relevant bullets for each application; omit this internal note from exported resumes.

### Travel Expense Splitting App (Personal Project)

**Tech:** Next.js, React, TypeScript, Tailwind CSS

- Improved expense-entry and settlement UX, including inline calculation, clearer split flows, and consistent display of settlement and suggested transfers.
- Built a categorized personal todo UI with grouped lists, drag-and-drop reordering, and local-first client sync after editing stops.
- Added expense detail and editing flows with client-side caching and conflict handling for concurrent changes.

Reference note for tailoring: this is primarily frontend product-improvement evidence. A supporting API exists but should not be named on the resume and is not the main story. Production deploy of the November-December work is unconfirmed. See [the December project review](github-project-signals.md#travelsplit-todos-editable-expenses-and-settlement-reviewed-2026-12-02). Omit this internal note from exported resumes.

## Education

**National Chung Hsing University**  
Master, Electrical Engineering | 2014 - 2016

**National Chiayi University**  
Bachelor, Electrical Engineering | 2010 - 2014
