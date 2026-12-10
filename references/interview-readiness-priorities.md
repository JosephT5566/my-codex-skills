# Interview Readiness Priorities

Use this as the canonical source for Joseph's preparation priorities. His professional frontend and
product experience remains the starting point for Frontend, Product, Full-stack Product, and
product-facing AI roles. Select one primary practice focus and at most one proof-building exercise.

## Choose the immediate priority

Updated 2026-12-08. Follow the dated career-direction plan below as the current default. The
2026-10-23 default (a measured frontend architecture/performance case study, connected to
product-oriented system design and the ability to review, explain, and verify AI-assisted changes)
is now Priority 4 on TravelSplit, after the Houzz interview story and the `english-learning` /
`expense-app` proofs.

Treat interview preparation and capability evidence as separate decisions:

- When an upcoming interview includes algorithms, the user requests DSA, or the user is actively
  preparing for companies with an expected algorithm screen, make timed DSA a primary practice track.
  Confirm a specific interview's format and allowed languages when supplied material does not establish them.
- When no algorithm interview or DSA goal is identified, start with frontend architecture/performance
  and a product-system deep dive. Offer DSA as a separate interview-preparation track without making it
  an unconditional prerequisite to applying or improving the portfolio.
- An explicit target interview, user-selected topic, time constraint, or language choice overrides defaults.

The 2026-10-23 reviewed postings included frontend-anchor entry, allocation by existing strengths, and
heavy use of coding agents. These observations support practicing transferable product judgment.
They do not prove that all employers relax requirements or that AI replaces service ownership.

### 2026-12-08 career direction plan

Plan approved by Joseph on 2026-12-08. Everything below is planned work, not completed evidence.

- Mix: no new side project. Allocate about 70% of effort to features in existing projects that produce
  measurable evidence and about 30% to targeted practice. Continue applying in parallel with this work.
- Priority 1: Prepare a 5-10 minute Houzz frontend architecture/performance interview story using
  existing professional evidence (the +5.8% orders and +2.5% GMV mobile experiment, plus tradeoffs and
  failures). This is interview communication of already-recorded professional work, not a new measured
  case study.
- Priority 2: `english-learning` proof-building (planned): #147 traces, intended to use Langfuse; #64
  cost/latency events; #62 no-answer threshold plus an about-20-question eval set; #148 with adversarial
  tests; wrap the existing tool assistant as an MCP server; write a one-page FDE-style case study. This
  cluster was handed to the 路卡利歐 bot on 2026-12-08. #147 and #148 are approved `ai-ready` specs (as
  of 2026-12-07); #62 and #64 were still open without `ai-ready` as of 2026-12-08. None of this is
  implemented evidence yet.
  Status update 2026-12-10 (from `origin/main` @ `49524f6`): #147 closed 2026-12-08 with in-app debug
  details (PRs #151/#152), not Langfuse. The MCP wrap has layer 1 merged (PRs #153/#154, 2026-12-09: three read
  tools, authenticated local `/mcp`, owner-bound RLS); #150 is still open and nothing is externally exposed.
  #155 (per-user rate limit + embedding cache, `ai-ready` 2026-12-10) is the next planned piece, ahead of MCP
  layer 3 inbox write tools and layer 2 external access; MCP OAuth (layer 4) is a longer-term goal. #148,
  #62, #64, Langfuse, the eval set, and the FDE case study remain not done.
- Priority 3: `expense-app` (planned): AI writes should only create pending actions that the user
  confirms in the UI. Add adversarial tests: a hidden delete instruction in receipt text, same-name
  expenses in two ledgers, and idempotency-key replay. This addresses the Q31 assessed-practice gap
  (write-capable AI tools). Not implemented.
- Priority 4: TravelSplit (planned): a web-vitals LCP/INP before/after case study, fix issue #51
  (mutation cache updating the wrong spreadsheet after a mid-flight sheet switch), and wire existing
  `tests/*.test.mts` into CI. The measured frontend case study that earlier notes called the default
  proof target is this item, not a new app.
- Priority 5: Practice in parallel: product-oriented system design twice a week, 45 minutes spoken,
  focusing on async reliability and AI safety/eval; AI-allowed interview drills (write scope and tests,
  let an agent implement, then a 30-minute PR review); DSA at 2-3 TypeScript medium problems per week,
  with a sprint only when a technical/algorithm round is scheduled.

## Capability and proof-building priorities

| Priority | Expertise | Proof to build |
| --- | --- | --- |
| 1 | Frontend architecture and performance | Measure one critical flow. Explain state and component boundaries, cache behavior, bundle or rendering costs, accessibility, and loading/error/recovery UX. Show a justified change with comparable before/after evidence. |
| 2 | Product-oriented system design | Explain the same flow across user needs, frontend, API, data, authorization, failure handling, observability, and rollout. Compare alternatives under an explicit workload. |
| 3 | AI-assisted engineering judgment | Define requirements and acceptance criteria, bound agent tasks, review generated code, test behavior, and explain rejected alternatives. For AI product features, add structured-output validation, permissions, human review, and measured quality/latency/cost where relevant. |
| 4 | Behavioral and leadership communication | Prepare reusable stories about product impact, ambiguity, tradeoffs, collaboration, debugging, conflict, and influence. Mark professional versus project evidence. |
| 5 | Selective backend feature ownership | Use existing services to defend API contracts, relational data, authorization, transactions, idempotency, and recovery. Deepen only where a target role or observed failure justifies it. |
| 6 | Cloud and operational fundamentals | Defend the current deployment, CI/CD, secrets, health checks, observability, backup/restore limits, rollout, and rollback. Infrastructure specialization follows a role requirement. |

### Frontend architecture and performance

- 2026-11-13 sync (source notes dated 2026-08-25, imported 2026-11-11). Self-study only, not yet
  assessed and not yet applied. Covers resource loading (discovery before priority, critical
  request chains, waterfall diagnosis, code splitting versus chain depth, HTTP versions as
  infrastructure), main-thread rendering (preload scanner, script blocking, React versus browser
  render, long tasks, layout thrashing, transform/opacity), and Core Web Vitals (metrics as
  symptoms; LCP, INP, and CLS phases; lab versus field; Server-Timing; regression checks). The
  frontend hub adds no new facts. Earlier quiz gaps (lab versus field data, the three INP phases,
  hydration-time input delay) are addressed at the knowledge level only. The proof target remains
  open: a measured frontend performance case study with RUM / web-vitals attribution.

### DSA when an algorithm screen is a preparation goal

DSA means data structures and algorithms. TypeScript is Joseph's default because of existing fluency.
Python or another language is valid when he prefers it or a supplied interview constraint requires it.
Language choice supports clear implementation and explanation; it does not determine reasoning quality.

Use a curated pattern set: arrays/strings, hash maps, two pointers, sliding windows, stacks/queues,
binary search, linked lists, trees, heaps, graphs, intervals, backtracking, and dynamic programming.
Count a problem as retained after a timed independent re-solve and a spoken explanation of correctness
and time/space complexity. Track hints, error patterns, and re-solve dates rather than raw problem count.
Scale the plan to the interview date and diagnostic results. Do not impose a fixed quota before applying.

## Daily coaching rotation

Updated 2026-10-27 from the user's request. For recurring daily or periodic quizzes, rotate topics rather
than drilling the same category on consecutive days, and avoid repeated deep dives on one category within a
week unless the user asks. The rotation supplements the priority table; it does not change which
capabilities are most valuable to prove.

- Categories: frontend architecture and performance; product-oriented system design; full-stack API,
  database, and authorization; AI infrastructure and current AI engineering trends; AI/LLM application
  engineering; AI-assisted development judgment; behavioral; resume or self-introduction; career reflection.
- The user explicitly wants system design and AI infrastructure questions included. Schedule each about
  once or twice a week, with a mix of product-level whiteboard design and tradeoff or failure scenarios.
- AI infrastructure topics: LLM gateway and model routing, retrieval and embedding pipelines, evaluation
  and observability, cost and latency control, caching, agent and tool-calling boundaries (including MCP),
  permissions and safety, and streaming inference serving. Frame these at the level of a product engineer
  growing toward full-stack and AI roles, and require workload-based reasons for added components.
- Trend claims must come from a current source or be labeled uncertain; do not present a trend as
  established fact without support.
- Keep professional and project evidence separate in questions and feedback. Treat answers as assessed
  practice, not production evidence.

### Assessed practice log

Record dated, compact results here when the user completes quiz answers. These are assessments of an
answer, not proof of capability.

- 2026-10-27, frontend architecture and performance (scenario: INP 450 ms and LCP 3.4 s on a list or
  search results page). Strengths: layered diagnosis, correct mapping of INP to main-thread and DOM cost
  and of LCP to server rendering and streaming, named the cost of virtualization, and referred to A/B
  testing experience. Gaps: relied on Lighthouse (lab data) rather than field data (RUM) and INP
  attribution to find the slow interaction; verification lacked p75 comparison by variant and guardrail
  metrics such as conversion. The optional STAR case was not answered. The user is considering Sentry or
  the web-vitals library for RUM; he has not used web-vitals monitoring himself. Next practice: field data
  and attribution, experiment design, and an observability-introduction design question.
- 2026-10-28, AI infrastructure (scenario: expense-app semantic entry at 10x traffic with high p95
  latency, rising model cost, and provider 429/5xx errors; answers mixed design ideas, not claims of
  implemented behavior). The user said the topic was unfamiliar. Strengths: proposed a model router that
  sends requests to a small or frontier model, idempotency with state checks and a retry cap of two,
  semantic caching, and tracing with prompt logs, an evaluation suite, and a release gate; on the bonus
  question, proposed showing failure state, a retry button, and distinct handling for rate limiting and
  retry exhaustion. Gaps: retry detail (backoff with jitter, Retry-After, provider fallback, circuit
  breaker); the router's own latency and cost (rules first, then small model, then escalation); semantic
  cache isolation per user and near-miss risk for numeric inputs; missing latency, cost, error-rate,
  cache-hit, and escalation-rate metrics. Next practice: short learning pass on gateways, retries,
  caching, and LLM evals, then a narrower question on one of these. This is design-level assessed practice
  only; the project does not evidence a production gateway.
- 2026-10-29, product-oriented system design (scenario: shared expense ledger for 3-6 people with
  concurrent edits, offline resubmission, and budget-overrun notifications). Strengths: proposed
  request IDs with idempotency for offline resubmission, named last-write-wins and operational transform
  as conflict options, and clearly separated implemented evidence from design ideas. Project evidence:
  the expense-app AI agent write path uses request IDs with idempotency because processing is
  asynchronous; everything else in the answer was a design idea. Gaps: jumped to operational transform
  for a small group instead of version numbers with optimistic locking and field-level merge; did not
  compare sync options (SSE or hosted realtime versus WebSocket); no uniqueness constraint on
  (ledger, client request ID) was described; notification design (event fan-out and flood control) was
  unfamiliar; for the high-write bonus, named load balancing, autoscaling, caching, and rate limiting but
  not database write bottlenecks (partitioning, hot ledgers, batching, queue buffering). Next practice:
  conflict handling with optimistic locking, then a notification and event-driven design question. This
  is design-level assessed practice only.
- 2026-10-30, full-stack API, database, and authorization (scenario: shared ledger expense edited
  concurrently, with a duplicate offline add, on Supabase PostgreSQL with RLS). The user said the topic
  was unfamiliar and researched before answering. Strengths: described a version column for optimistic
  locking, a request ID with a uniqueness constraint against duplicate adds, 409 Conflict returning the
  latest version and data, field-level merge with its complexity cost, RLS plus an API-layer check, and
  a frontend flow that auto-merges non-conflicting edits and asks the user on real conflicts. Project
  evidence: expense-app implements an idempotency key and a transaction to prevent duplicate writes and
  keep them atomic; everything else was a design idea. Gaps: a replayed create should return the original
  result without changing the version; the uniqueness constraint should include the ledger, not only the
  user; the conditional update (UPDATE ... WHERE version = ?) and affected-row check were not described;
  RLS should check ledger membership rather than only matching the row's user ID; PATCH should send
  changed fields plus a base version so overlap can be detected. Next practice: a short SQL exercise
  on the conditional update and a membership-based RLS policy. This is design-level assessed practice only.
- 2026-10-31, AI-assisted development judgment (scenario: a coding agent's PR adds a CSV export of one
  ledger's monthly expenses; CI is green, tests mock the database; the endpoint takes ledger_id and month
  with no membership check, uses start + 30 days with BETWEEN, SELECT *, and writes note values straight
  into CSV). The user said the issues were not obvious at a glance and discussed them with an agent.
  Strengths: named missing authorization on ledger_id (IDOR) as the top risk, CSV formula injection, and
  unbounded result size; explained that CI only checks the logic and requirements someone thought of, so
  a missed security requirement passes; proposed an authorization test (user A cannot read user B) and a
  CSV injection test; wrote a structured follow-up instruction that prioritizes risks, asks for negative
  and real-database integration tests, forbids weakening existing assertions, and asks for findings,
  changes, results, and remaining risks. Gaps: missed the silent data-correctness bug (30-day month
  range loses the 31st and spills into the next month; BETWEEN includes the next month's first instant;
  time zone not handled), invalid month returning 500 instead of 400, and SELECT * over-fetching; the
  tests did not name boundary-date cases (1/31, 2/28, 12/31) or explain that a mocked database cannot
  verify SQL, RLS, or date boundaries; the follow-up instruction was generic, not scoped to the export
  endpoint, had no checkable acceptance criteria, and "do not unnecessarily change production code"
  would discourage the fix. Evidence: the user said this kind of AI-generated-code review only comes up
  in personal projects, not at Houzz; the STAR bonus was answered only at that level. Next practice:
  write acceptance criteria and a scoped agent instruction for a small change, and a short exercise on
  date-range boundaries and real-database tests. This is design-level assessed practice only.
- 2026-11-02, AI/LLM application engineering (agent tool-calling error handling and evaluation;
  scenario: expense-app semantic entry upgraded to a tool-calling agent with find_ledger, find_member,
  and create_expense, for the input "dinner with Xiaoming yesterday, 1200, split evenly, put it in the
  roommates ledger"; the ledger is hypothetical because expense-app scopes data as household versus
  personal and has no ledger concept). A first version sent on 2026-11-01 (receipt parsing with a JSON
  missing currency or a string amount, item sum 480 versus total 520, a ledger_id the user does not
  belong to, and a duplicate create_expense call in one request) was not answered. The user said he
  could not answer in detail but tried. Strengths: treated prompt and model output as a trust boundary
  that still needs real server-side authentication; proposed a validate function before writing and
  asking the user to fill in or fix data; resolved same-name members by ID and capped retries to avoid
  agent loops; split tests into function-logic unit tests without an agent fixture and model I/O tests
  with an agent fixture (needs the API); separated design ideas from implemented behavior. After
  feedback he highlighted as important that validation and permission errors should not be retried by
  the model, only transient errors (5xx, timeout) get bounded retries with the same idempotency key, and
  that the auth layer keeps an agent from reaching data it should not. Gaps: validation was not layered
  (schema format versus authorization versus business rules such as split shares summing to the
  amount); the create_expense parameters listed table columns, including payer_email, instead of
  having the server inject identity fields from the session; same-name matches should return a
  candidate list (ID, name, email prefix) and ask the user; no error classification for retry versus
  stop; evaluation had no release gate (normal, ambiguous or missing-data, and malicious or
  hallucinated cases such as a foreign ledger_id or prompt injection, with tool-call format accuracy,
  wrong-write rate near zero, clarification rate, and no regression across prompt changes); the
  confirmation-card bonus was not answered. Evidence: expense-app implements a request ID with
  idempotency and a transaction on the AI write path; the tool-calling agent and evaluation set are
  design ideas; RLS (#58) and the Gemini gateway (#62) under roadmap issue #64 are planned, not
  implemented. Next practice: an evaluation set with a release gate, the confirmation-card tradeoff, and
  layered authorization. This is design-level assessed practice only.
- 2026-11-03, behavioral (production incident handling, paired with the skill-gap themes production
  debugging, incident response, and deployment and rollback). The question asked for a STAR story about
  debugging and fixing a production problem. The user said he has little direct incident-troubleshooting
  experience and asked for a scenario and best practices, so the coach gave one: a search results page
  redesign released behind a feature flag to 50 percent of users; p95 latency rose from 400 ms to 3.5 s
  and 5xx from 0.2 percent to 4 percent, only on the new version, with a new sort-field query on the
  backend. Answers: first stop the bleeding by finding the impacted code change or page and trying a
  revert or feature switch; from Houzz experience with Coralogix, start from error messages, check the
  page and failed component, trace back to likely missing response data, then the API logic; notify
  stakeholders to change it or submit the fix himself, complete related tests before reopening, and add
  a feature switch as appropriate; after the root cause, fix plus unit tests and keep monitoring the same
  warning message. Strengths: mitigation before root cause; outside-in troubleshooting grounded in real
  Coralogix use; fix plus test plus continued monitoring. Gaps: quantify impact and timeline and
  correlate with recent deploys before choosing a mitigation; compare new versus old version traffic
  splits; check the backend and database (traces, slow queries, missing index, heavier query); reopen
  with gradual rollout (1, 10, 50, 100 percent) and metrics at each step; the post-incident review should
  ask why it was not detected earlier (integration tests, performance tests, latency and error-rate
  alerts, pre-production data volume) and improve detection, not only the bug; stakeholder communication
  (status, impact, next update time). After feedback he agreed that detection capability and database
  and traffic-split evidence are important. Evidence: professional evidence is monitoring and diagnosing
  frontend errors in Coralogix at Houzz (page, component, missing response data, API logic); he has no
  direct end-to-end incident ownership story yet, and the scenario answers were conceptual. Reference:
  `engineering-lifecycle/production-incident-checklist.md`. Next practice: a 60-90 second STAR from a
  real Houzz case, plus a follow-up question on this scenario planned this week. This is design-level
  assessed practice only.
- 2026-11-04, AI infra (embedding v2 backfill pipeline: retries, resumability, rate limiting, and
  monitoring, paired with the skill-gap themes AI engineering second half and production
  observability). Hypothetical scenario: english-learning upgrades its embedding model to v2; a backfill
  CLI re-embeds all notes and sentences while user-added content still uses background embedding; the
  provider returns many 429s and some 5xx, and the CLI is interrupted midway. Parts: retry strategy,
  resumability and idempotency with the version switch, rate limiting and priority between realtime and
  backfill, and monitoring metrics; bonus: implemented versus design-only. Answers: 429 means too many
  concurrent requests, so use jitter to spread retries and Retry-After when provided, record retry state,
  and stop and update state at the retry limit; keep a state table and rerun only specific states such
  as failed, serving v1 until the backfill is confirmed complete, then switch to v2; use the API service
  rate limiter to reduce request volume; check embedding switch completion rate, correctness of context
  tests under v2, and build an eval. The bonus part was not answered. Strengths: jitter plus
  Retry-After; a state table with rerun of failed only; v1 until complete, then v2; completion rate and
  v2 quality as launch metrics. Gaps: error classification (retry 429, 5xx, and timeouts; do not retry
  400, 401, or 403; pause the whole run on repeated failures); an in_progress state with timeout reclaim
  and an upsert keyed by (content id, model version) for idempotency; an explicit switch threshold
  (coverage plus eval not worse than v1) and a rollback flag; separate priority queues or token-bucket
  quotas for realtime versus backfill, with backfill yielding on 429 (a single rate limiter only slows
  everything); monitoring lacked process health (429 and 5xx rate, retry and failed counts, realtime p95
  latency, backfill speed and ETA, cost). Follow-up: he asked about token buckets and how they differ
  from a rate limiter; the coach explained that a token bucket is one algorithm for implementing a rate
  limiter, controls sending speed, is typically combined with a concurrency cap, and can be split into
  two buckets for realtime and backfill. Evidence: design-level only. english-learning actually has
  versioned vectors, hash-guarded background embedding, a backfill CLI
  (apps/api/app/embedding_backfill.py, with --retry-exhausted), DB-level retry for document
  embeddings (up to 3 attempts at about 1/4/16 minutes with jitter, then marked exhausted; #47,
  commit cb20956), and a retryable 503 on provider failure. His answer "rerun only failed items"
  matches that implemented design. Still planned, not implemented: query-side retry and rate
  limiting (#63; today an 8 s timeout and 429 mapped to provider_rate_limited, no Retry-After
  handling), cost observability (#64), and the realtime/backfill priority split; tracked under
  roadmap #66. Implementation facts verified on 2026-11-04 from public GitHub (code, commits, issue
  states); not verified as running in production. No production
  experience is claimed. Next practice: a short design note or issue in english-learning for a priority
  queue plus token bucket and backfill CLI flags (--max-rps, --concurrency); reading: Amazon Builders'
  Library "Timeouts, retries and backoff with jitter" and Google SRE Book "Handling Overload". This is
  design-level assessed practice only.

- 2026-11-09, product-oriented system design (quiz Q11: shared-ledger budget-overrun notifications;
  3-6 members per ledger, monthly category budgets, in-app plus Web Push at 80 and 100 percent,
  about 20k ledgers, 50 writes/s peak, and offline replay of about 10 expenses). Answers: detect the
  threshold in the transaction and roll back on failure, then hand push to a background worker;
  unsure about deduplication, proposed request IDs, monthly-once behavior with periodic re-validation,
  and re-triggering after spend drops below the threshold; revision traffic splitting and rollback
  to the previous revision, with a failed-state table and bounded retry for push 5xx. Strengths:
  worker decoupling, bounded retry with recorded failures, revision-based rollback, and an honest,
  precise account of implemented idempotency limits. Coach feedback: an expense write must not depend
  on crossing a threshold. In one transaction, write the expense, recompute the monthly category total,
  detect before < threshold <= after, and insert a transactional outbox event so event recording and
  expense commit are atomic; direct push risks phantom notifications on rollback or lost notifications
  after a post-commit crash. Serialize concurrent writes per ledger with SELECT ... FOR UPDATE or
  enforce the relevant invariant with a uniqueness constraint. Request IDs cover request retries,
  not monthly-once delivery; use a notification log with unique (ledger_id, category_id, threshold,
  month) and INSERT ... ON CONFLICT DO NOTHING before sending. Offline replays hit that constraint
  after the first event; optional short-window coalescing reduces floods. A drop below the threshold
  neither retracts nor re-notifies within the month; edits/deletes use the same recompute, and a jump
  from 70 to 110 percent sends only the 100 percent notice. Detect on writes; schedules are for
  reconciliation, not periodic re-validation. Retry 5xx/timeouts with a cap, exponential backoff, and
  jitter, then mark failed; 410 Gone means an expired subscription, so deactivate it without retry
  (missed in the answer). Monitor outbox backlog and oldest-event age, send success rate, 5xx/410 rates,
  crossing-to-delivery latency, and notifications per ledger for duplicates. Add ledger/user feature
  flags at 1/10/50/100 percent and a kill switch that pauses sending while the outbox keeps recording.
  Evidence: expense-app has no similar notification design. Its real AI-entry implementation uses
  (user_id, request_id) plus input_hash: same ID and input returns the saved result; changed input with
  the same ID returns 409; a new ID is a new operation and can duplicate it. Retry content exists only
  in the original page's memory. Outbox, notification deduplication, and push retry/410 handling are
  design-only. Reading given: microservices.io "Transactional outbox", RFC 8030 on subscription expiry,
  `engineering-interview-drills/async-workflow-recovery.md`, and
  `engineering-interview-drills/transactional-concurrency.md`. Next practice: notification/outbox design
  has now been practiced; an optional expense-app budget-notification design issue is deferred until
  the user asks. This is design-level assessed practice only.
- 2026-11-10, AI-assisted development judgment (quiz Q12: review an AI-authored deployment PR
  for `english-learning`, also practicing cloud deploy and checkable acceptance criteria). The
  hypothetical PR claimed CI was green, rebuilt the image at deploy time once each for staging
  and production, wrote the database connection string and a long-lived service account key into
  workflow environment variables, skipped a zero-traffic candidate and sent the new revision to
  100 percent traffic, ran in one job an Alembic migration that made a previously nullable
  column `NOT NULL` then immediately `DROP` an old column, and used a smoke test that only hit
  `/health` against a mocked database. The user said this was closer to SRE work and was
  unfamiliar. Answers: putting the connection string and SA key in env is dangerous; secrets
  should go in Secret Manager; test new behavior at zero traffic after publishing a revision,
  then gradually shift production traffic; keep the old column and change the related backend
  methods rather than immediately `DROP` it; old and new code should coexist behind a feature
  switch, and the new version must run without the old column before evaluating `DROP`; rolling
  back the Cloud Run revision leaves the database migration's schema change; at zero traffic,
  verify with a smoke test and look at tracking before shifting traffic. Strengths: correctly
  rejected long-lived secrets in workflow env; zero-traffic then gradual traffic shift; kept the
  old column and required new code to work without it before `DROP`; clearly stated that
  revision rollback does not undo a breaking migration. Gaps: treated rebuild-at-deploy for
  staging and production as acceptable, missing image drift (build once and promote the same
  digest); did not explain why CI green is still unsafe (mocked `/health` does not exercise the
  real migration, auth, or changed read/write path); missed nullable-to-`NOT NULL` risk
  (existing nulls and old writers still inserting `NULL`); expand-and-contract was incomplete
  (no backfill-then-constrain sequence, and `DROP` must be a later contract migration after old
  revisions are gone); acceptance criteria were too vague (only "smoke test" and "tracking"),
  without 4-6 pass/fail checks for a single image digest, secret injection, authenticated
  real-database smoke on the changed path, pre-shift 5xx/latency versus baseline, and
  backward-compatible schema so traffic rollback still works; did not label what was already
  implemented in `english-learning` versus designed in this answer. Evidence: design-level
  assessed practice only, not professional SRE or production service ownership.
  `english-learning` already has project-level zero-traffic candidate verification,
  authenticated smoke, promotion, schema-compatible rollback, WIF, and secrets boundaries; these
  remain project evidence, not professional SRE experience, formal on-call ownership, or
  production service ownership. The "build once and promote the same digest" rule and timing of
  `DROP`/`NOT NULL` were identified in feedback as today's design. Reading given: Martin Fowler
  "Parallel Change", Google Cloud Run "Rollouts, gradual rollouts, and traffic migration", and
  Secret Manager overview. Next practice: write checkable acceptance criteria and a scoped agent
  follow-up for a small deploy or migration change; a short expand-and-contract exercise on
  nullable-to-`NOT NULL` plus later `DROP`. This is design-level assessed practice only.
- 2026-11-11, frontend architecture and performance plus observability (quiz Q13; follow-up to
  the 2026-10-27 gap on field data and experiment guardrails). Hypothetical scenario (all
  numbers hypothetical): a React/Next.js search results page redesign rolled out behind a
  feature flag to 10% of users; Lighthouse score rose from 72 to 88, but RUM showed mobile INP
  p75 rising from 180 ms to 320 ms, LCP roughly unchanged, and search-to-product-click
  conversion slightly down. Answers: Lighthouse may have improved due to other metrics; worse
  INP possibly came from a larger bundle, long main-thread tasks from new expensive JS, async
  waiting, or longer React render; use DevTools Network or add `web-vitals/attribution`, which
  the user said he has not used yet; reduce synchronous recompute wait by caching after initial
  load and not refetching, re-render only the currently displayed list, and keep monitoring INP
  and continue rollout if it improves. Strengths: identified main-thread blocking, expensive JS,
  and React render time as INP drivers; re-rendering only visible items points toward
  virtualization; tied rollout to monitoring INP. Gaps: did not explain lab versus field
  (Lighthouse measures page load in a simulated environment with no real interactions, so it has
  no INP, only TBT as a proxy; real low-end mobile devices differ); conflated bundle size
  (mainly load, indirect for INP via hydration-time input delay) and async waiting (network
  awaits after handlers are not part of INP, which ends at next paint) with INP causes; missed
  the three INP phases (input delay, processing duration, presentation delay) and hydration-time
  interactions; DevTools is local only and cannot see field data; did not name attribution
  fields (`interactionTarget`, `interactionType`, `inputDelay`, `processingDuration`,
  `presentationDelay`, `loadState`, `longAnimationFrameEntries`) or slicing dimensions (flag
  variant, device class/mobile versus desktop, browser, page type, interaction target) and
  comparing variant-vs-control p75 delta; fix lacked concrete React techniques (immediate
  checkbox state then deferred list update with `useTransition`/`useDeferredValue`, memoized
  filtering, list virtualization, chunking/yielding or Web Worker for heavy recompute), and
  "cache after load" only helps if recompute inputs repeat; rollout lacked pre-written pass/fail
  thresholds (mobile INP p75 not worse than control beyond a small margin, ideally back under
  the 200 ms "good" threshold; conversion not significantly below control; JS error rate and LCP
  not worse; enough samples and 1-2 days per stage; otherwise turn flag off) and ignored the
  already-dropping conversion as the key guardrail signal. Bonus Houzz A/B STAR was not
  answered. Evidence: design-level assessed practice only; `web-vitals` attribution / RUM
  instrumentation is not yet used in practice. A/B testing and product-oriented frontend remain
  Houzz professional experience, but this answer did not add new professional evidence. Reading
  given: web.dev "Interaction to Next Paint (INP)", web.dev "Find slow interactions in the
  field", and React docs useTransition. Next practice: answer the Houzz A/B test 60-second STAR;
  a small exercise adding `web-vitals` attribution INP reporting to a personal project (e.g.
  english-learning or expense-app) and writing rollout thresholds.
- 2026-11-12, AI infra (quiz Q14: LLM gateway retry placement, time budget, rate limiting and
  cost, caching, and observability), based on an english-learning hypothetical. Implemented
  project context: #70 read-only assistant with a maximum 3-step tool loop (`search_cards`,
  `get_due_cards`, `get_review_stats`), SSE streaming, and Gemini Flash-Lite; #91 15-second
  heartbeat, 25-second assistant deadline, and Cloud Run 30-second timeout; #73 request-ID
  structured logs covering success, step limit, timeout, provider failure, and SSE early
  disconnect. Planned only, not implemented: #77 rate limit and cache, #63 query-side retry and
  limit, #64 cost observability. Hypothetical scenario (not an actual production incident; all
  scenario numbers hypothetical): the assistant opens to 50 beta users; evening peak logs show
  provider 429/5xx bursts, about 10% of runs timing out mostly at step 3, and regenerate spam
  tripling daily token cost. The user said the topic was beyond his current understanding but
  attempted an answer. Answers: before any text is sent, treat it as server overload, notify the
  user to wait, or retry on the frontend with jitter / Retry-After; mid-stream, use the recorded
  request ID to auto-retry or ask the user. Asked the purpose of per-user limiting; for regenerate
  spam, use the backend request ID as an idempotency key and disable the frontend submit button.
  Cache key could include the request ID unique constraint; cache embeddings and tool results; do
  not cache final answers because they can vary with questioning time. Bonus metrics question was
  not answered. Strengths: jitter plus Retry-After; frontend submit guarding; embeddings are
  cacheable; final answers generally should not be cached. Gaps: 429 and 5xx are provider-side
  errors, so retries belong in the backend gateway, not the frontend. Before the first token,
  retry transparently with exponential backoff plus jitter, honoring Retry-After, only if the
  remaining deadline allows it; otherwise use a fallback model or return a fast clear error.
  Mid-stream cannot silently retry because it would produce duplicate or inconsistent text; keep
  partial output, mark the answer interrupted, and offer regenerate. The request ID is for tracing
  and cannot resume a stream from the interruption point. Deadline propagation in this
  hypothetical design: each step gets min(remaining time, a step cap of about 8 seconds); reserve
  about 5 seconds for the final answer; at step 3 near the deadline, answer with tool results
  already gathered instead of letting the whole run time out. Per-user limiting provides fairness
  on a shared provider quota (429 means quota is exhausted), cost control, and service protection.
  Enforce at the backend gateway per `user_id`; frontend limits are bypassable and only auxiliary.
  Combine 1 concurrent run per user, requests per minute, and a daily token budget, with a clear
  message when the budget is used up. An idempotency key does not stop regenerate: each regenerate
  is a new intent and should count as a new request. Frontend should disable the button and cancel
  the previous request with `AbortController`. Backend should cancel the same user's previous run
  when a new one starts (latest wins), add a per-message regenerate cap, and count those attempts
  toward the daily token budget. A request ID is useless as a cache key because it is unique every
  time and always misses. Embedding cache key = model, version, and hash of normalized text
  (shareable across users; contains no user data). Tool-result cache key = `user_id`, tool name,
  args hash, and data version, with a short TTL (`get_due_cards` changes after reviews). Final
  answers generally should not be cached; if cached at all, only per user when prompt and data
  version are exactly the same. Isolation depends on `user_id` plus database authorization (RLS),
  not the cache key alone. Bonus (unanswered) reference metrics: provider failure rate
  (hypothetical example: above 5% over 15 minutes), timeout rate sliced by step, and per-user
  daily tokens (hypothetical example: above 5 times the median). Set thresholds from one week of
  baseline data, then use multiples of usual values. Evidence: design-level assessed practice
  only; no professional or production LLM gateway experience, and no professional production
  rate-limiting experience established by this answer. This answer did not add new professional
  evidence; #77, #63, and #64 remain planned. Reading given: AWS Builders' Library "Timeouts,
  retries and backoff with jitter"
  (https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/). Next
  practice: in english-learning, design deadline propagation plus a per-user concurrent-run limit
  (ties to #77 and #63); the Q13 bonus Houzz A/B 60-second STAR is still pending.
- 2026-11-13, full-stack API/DB (quiz Q15: zero-downtime schema migration and rollback).
  Hypothetical scenario (not an actual expense-app requirement; all scenario numbers
  hypothetical): expense-app shared ledger adds multi-currency; change `expenses.amount numeric`
  (TWD default) to `amount_minor bigint` plus `currency char(3) NOT NULL`; about 2 million rows,
  Supabase Postgres with RLS; Cloud Run rolling deploy with old and new versions serving
  concurrently; old iOS and Web clients may remain for weeks. Answers: run the migration before
  the new code deploy so old code still works against the new DB; add a corresponding SELECT
  check into the NOT NULL update SQL so NOT NULL happens under safe conditions; on error, roll
  the related API back to the old version so the program keeps running, avoiding DB rollback
  unless necessary. Bonus: first asked what an API contract means, then said the `currency`
  returned to the frontend should be valid; the backend switches which column to use via a
  feature switch; safely removing `amount` depends on monitoring the feature-flag switch result;
  stop writing and drop the column only after old clients are gone. Strengths: migration-first
  and old-code compatibility, the core of expand/contract; prefer code rollback over DB rollback;
  contract-phase ordering (stop writing, then drop, only after old clients are gone); instinct to
  validate `currency`. Gaps: spell out the expand/contract phases explicitly. Add nullable columns
  first (`currency` default `'TWD'`). Deploy dual-write with reads still on the old column, plus
  a trigger that fills `amount_minor` from `amount` when it is NULL, because old code still writes
  only `amount`. Use batched, resumable backfill by primary key (hypothetical example: 5,000 to
  10,000 rows per transaction, with pauses between batches), rather than one hypothetical
  2-million-row `UPDATE` with long locks and WAL bloat. Add `NOT NULL` safely with
  `CHECK (amount_minor IS NOT NULL) NOT VALID`, then `VALIDATE CONSTRAINT` (validation does not
  block reads and writes), then `SET NOT NULL`; Postgres 12 and later (PG12+) can use that check
  without rescanning. Switch reads behind a feature flag. Contract last. Rollback: code can roll
  back in all phases before writes to `amount` stop; for a conversion bug, flip the flag back,
  fix, and rerun backfill. The irreversible point is stopping writes to `amount` or dropping
  `amount`. Mitigate with a long dual-write period, comparison of old and new values, and
  old-client usage near zero. API contract: additive during the transition (the response carries
  `amount`, `amount_minor`, and `currency`); the flag controls the read source and conversion,
  not the response shape. Keep `amount` semantics TWD for old clients (convert, or hide/block
  non-TWD entries for old apps, plus a forced-update minimum version). Validate `currency` against
  an ISO 4217 allowlist plus a DB `CHECK` or foreign key. Decide removal from request logs of app
  version or `User-Agent` staying near zero for a period, plus forced update; optionally add a
  `Deprecation` header. Evidence: design-level assessed practice only. The user did not separate
  Houzz, personal-project, and conceptual experience. This answer did not add new professional
  evidence or establish professional or production zero-downtime schema-migration experience.
  Reading given: PostgreSQL `ALTER TABLE` documentation, focusing on `NOT VALID` and
  `VALIDATE CONSTRAINT` (https://www.postgresql.org/docs/current/sql-altertable.html). Next
  practice: state whether expense-app has done similar migrations and separate Houzz,
  personal-project, and conceptual experience; the Q13 bonus Houzz A/B 60-second STAR is still
  pending.
- 2026-11-16, AI/LLM application engineering (quiz Q16: english-learning #72 single-card
  extraction extended to hypothetical whole-article batch extraction). Hypothetical scenario
  (all scenario numbers hypothetical). The user said he was unfamiliar but attempted an answer.
  Answers: schema-pass does not mean content is correct; use server rules for deduplication and
  card count; fix only failed cards; use evals. Strengths: separated schema validity from content
  correctness; identified server validation, selective repair, and evaluation. Gaps: enforce card
  count with schema `maxItems` plus a server re-check. A reading in the example field and words
  absent from the source can pass the schema, so server rules must require a full example sentence
  containing the target word and kana-only reading; normalize words before deduplicating, including
  against existing cards. Drop words not found in the source instead of asking the user to confirm
  them all. Accept good cards and retry only failed cards once, passing the error reason. Retry
  429/5xx, timeout, or malformed output; content errors such as hallucination do not trigger that
  retry policy. The 410 disable rule does not apply here. Evals should measure extraction quality,
  not tool use; expand the gold set to 50-100 cases. Metrics: hallucination rate (hypothetical
  target: at most 1%), field accuracy (at least 95%), duplicate rate (0), recall (no worse than
  the old model minus 2 points), latency, and cost. Compare model changes against the old model,
  roll out to small traffic, and monitor user edits and deletes of cards. Evidence: design-level
  assessed practice only for the batch design; no new professional evidence. The user attributed
  schema checks to expense-app, but #72 belongs to english-learning. Implemented project evidence
  is single-card server-side schema validation, extraction only with user consent, 8 gold cards,
  and injection cases; whole-article batch extraction remains conceptual. Next practice: choose
  one gap, either server rules for batch validation or eval metrics, and answer narrowly.
- 2026-11-17, product-oriented system design (quiz Q17: Houzz-like home-goods search
  typeahead). Hypothetical scenario (all scenario numbers hypothetical). Answers: drop stale
  responses that do not match the current input; avoid `ILIKE` on the primary database; put hot
  prefixes in CDN or cache; personalization breaks caching; build the new index as its own
  migration; watch INP and search interaction time to decide ramp-up. Strengths: stale-response
  guarding, primary-database protection, prefix caching, awareness of personalization's cache
  impact, and separate index migration. Gaps: debounce input by 150-250 ms rather than throttle,
  require at least 2 characters, cancel the previous request with `AbortController`, and use an
  increasing request sequence number so only the latest response is shown. At about 3,000 QPS,
  use a search engine (OpenSearch edge n-gram or completion suggester) or at least a read replica.
  `ILIKE '%x%'` cannot use a normal index; `pg_trgm` GIN is risky at 5 million rows with a p95
  target of 150 ms. Cache generic prefix suggestions in CDN or Redis with a 1-5 minute TTL;
  personalize by server-side reranking of the top roughly 50 generic candidates, and never put a
  user ID in the cache key. Build the index in the background and switch an alias, or use
  `CREATE INDEX CONCURRENTLY`; ramp with a feature flag at 1/10/50/100 percent. Primary metrics:
  suggestion API p95 and error rate, suggestion CTR and post-search conversion, and zero-result
  rate. Bonus Houzz A/B partial STAR: per-feature switching flag, traffic split, matching tracking
  logs, and conversion comparison at each traffic level to decide ramp-up. Missing: a concrete
  feature, ramp thresholds and observation days, and a real result number. Evidence: design-level
  assessed practice only for the search design. Real input-related experience uses throttle; the
  rest is conceptual, and the user has never used a search engine. The Houzz A/B bonus draws on
  real experience but remains an incomplete STAR. Next practice: finish that STAR with a concrete
  feature and result number, then answer a narrower search or caching question.
- 2026-11-18, AI-assisted development review and verification plus spec-driven flow (quiz Q18:
  acceptance criteria and local Codex instructions for a recurring expense). Hypothetical
  scenario (not an actual expense-app requirement; all scenario numbers hypothetical): monthly
  rent of 15,000 due on the 31st, with a daily scheduler to be implemented by local Codex. The
  user said he previously relied on a grok agent for this kind of work. Answers: day 31 falls
  back to the last day in short months; check member permission; avoid duplicate writes; use a
  separate agent to review against the spec. Strengths: month-end fallback, authorization,
  duplicate prevention, and independent spec review. Gaps: make conditions decidable with
  Given/When/Then, including posting on February 28, February 29 in leap years, and returning to
  March 31. The backend must compute the due date in the ledger timezone (`Asia/Taipei`), beyond
  frontend display. Enforce a DB unique constraint on `(recurring_id, period)` with
  `INSERT ... ON CONFLICT DO NOTHING`; app-level check-then-insert fails under concurrency.
  Require 403 for non-members and define a rule for removed members. Define scheduler-outage
  catch-up by backfilling at most one entry per period. The Codex instruction lacked forbidden
  scope, which tests must hit real Postgres, and a reporting format (diff stat, exit code, failing
  lines). Frontend plus API plus migration was too broad: implement the backend first, then the
  frontend in the next phase. Review judgment: reject the out-of-scope auth middleware refactor
  to a separate branch; verify tests cover the acceptance criteria, including real-DB concurrency,
  February, and timezone edges; rerun locally, then obtain an independent review against the spec.
  Bonus was skipped. In interviews, state personal acceptance criteria and rejection standards
  rather than only "delegate to an agent". Evidence: design-level assessed practice only, no new
  professional evidence. Next practice: rewrite the acceptance criteria and Codex instruction
  himself, then attempt the skipped bonus.
- 2026-11-19, cloud deployment, rollout, and rollback (quiz Q19: english-learning on Cloud Run).
  Hypothetical scenario (all scenario numbers hypothetical). A new revision changes the
  card-extraction prompt and renames an API response field. Error rate rises from 0.3% to 4% within
  10 minutes while health checks pass. The original behavioral STAR question on a data-driven ramp
  decision in a prior role was replaced at the user's request because behavioral practice is not a
  current priority. No behavioral answer was given or assessed. The user did not separate real
  experience from conceptual answers, so it is unknown whether he has split Cloud Run revision
  traffic. Answers: health checks only verify connectivity; unsure what liveness and readiness
  mean; add a post-deploy eval for prompt impact; Cloud Run can split traffic across revisions,
  and the fastest rollback routes all traffic to one revision; a DB migration affects rollback;
  use API versioning (v1/v2) for compatibility; monitor API p95 latency and error rate. Strengths:
  post-deploy prompt eval, revision traffic rollback, and migration awareness. Gaps: liveness
  checks whether the process is alive so it can be restarted if hung. Readiness/startup probes
  check whether it is ready for traffic (DB and config loaded). Both can pass with a bad prompt
  because they do not check output correctness. Deploy with `gcloud run deploy --no-traffic`
  and smoke-test 3-5 fixed real requests against the new revision tag URL, checking status,
  response schema, and gold cases before shifting traffic. Ramp with
  `gcloud run services update-traffic --to-revisions NEW=5` and roll back with
  `--to-revisions OLD=100`. Revision rollback leaves destructive migrations, bad data already
  written, and cached frontend JS talking to the wrong backend unresolved. Keep migrations additive,
  record the writing revision, and use a cleanup script for bad data. For a single field rename,
  use expand/contract (return both fields, migrate the frontend, and remove the old field after
  traffic from old clients stops) instead of a full v2, as in Q15. Compare the new revision with the
  old one instead of the overall average. Roll back if 5xx exceeds 1% or 2x the old revision's
  rate for 5 minutes. Halt the ramp if p95 rises 30% for 10 minutes. Roll back if the extraction
  schema failure rate exceeds 2%. Evidence: design-level assessed practice only, no new professional
  evidence. Next practice: state which parts were actually done or rehearsed and which were
  conceptual.
- 2026-11-20, AI infrastructure: RAG retrieval quality and no-answer handling (quiz Q20: Q&A
  over the user's own english-learning cards). Hypothetical scenario (all scenario numbers
  hypothetical). Retrieve the top 5 cards, then ask an LLM. Implemented in english-learning:
  semantic search with versioned vectors, background embedding, a backfill CLI, SQL filtering
  before ranking, and 503 on failure. Eval results were 1.0 on the synthetic set and 8 of 9 hits in
  the top 5 on the real corpus. Results appear as a ranked list, and RAG is unimplemented. The
  user has no experience in this area from his prior role. He said the concept was new and plans
  to evolve vector search into reliable RAG. Answers: a fixed top 5 can lead to confident answers
  based on wrong data; avoid hard-coding a threshold, log results, and run regression checks;
  the backend decides when to return not found, and the frontend displays the API result; use
  rules or scores to gate evidence before the LLM; enforce ownership in SQL or RLS because
  prompt-only filtering cannot enforce access. Test exact match, misspelling, semantic query,
  no-answer, and near-miss. Track recall@5, no-answer refusal, p50/p95 latency, and cost.
  Strengths: backend-owned no-answer decision, evidence gate, data-layer authorization, broad
  test cases, and clear separation of implemented behavior from design ideas. Gaps: top-k
  always returns 5 in this scenario. Gate on the top-1 score, the gap between top-1 and top-5,
  and lexical match. Set the threshold using labeled answerable and unanswerable queries,
  balancing false refusals against wrong answers, and recalibrate when the embedding model
  changes. Return `found: false` and skip the LLM to save cost. Have the frontend offer a next
  step and let the prompt allow "insufficient data". Hybrid retrieval combines keyword search
  (Postgres full-text or `pg_trgm`) with vector search using RRF, is cheap in Postgres, and fixes
  single-word lookup. Cross-encoder reranking of the top 20-50 helps with polysemy at about
  50-200 ms plus API cost. Skip it when users have a few hundred cards and hybrid retrieval is
  accurate enough, or when the latency budget is tight. Authorization: apply
  `WHERE user_id = :uid` in retrieval SQL before scoring similarity, using the ID from a
  verified token instead of request parameters. Prompt injection can expose data already in
  context. Evals: add polysemy and words found only in another user's cards (should return not
  found), with 10-20 cases per category and 50+ total. Track false-refusal rate alongside
  refusal rate, and add MRR. Bonus skipped: structured output with cited card IDs validated
  against the retrieved set and example sentences matched to card source text. Evidence:
  design-level assessed practice only, no new professional evidence. Next practice: label a
  small answerable/unanswerable set and pick a threshold.
- 2026-11-23, frontend architecture and performance (quiz Q21: Next.js SSR product
  detail page). Hypothetical scenario (all scenario numbers hypothetical). Mobile LCP
  p75 is 3.8s against a 2.5s target, and the hero image is the LCP element. Live product
  and recommendation queries on every request put HTML TTFB at about 900 ms. A client
  component fetches the hero URL from `/api/product/:id` after hydration, then starts
  the image download. The image is a 2400px-wide JPEG with `loading="lazy"` and no
  `srcset`. Two synchronous third-party scripts (A/B and analytics) run in the head, and
  font CSS loads through an extra `@import` layer. Answers: cache common product queries
  or serve them via CDN while watching for stale data, especially for personalized
  queries. Move the image URL into SSR to start the download before hydration while
  watching TTFB. Add `srcset` for display size and device pixel ratio. Use
  `web-vitals/attribution` in RUM with `onLCP` and `onTTFB`, tracking p50 and p95.
  Strengths: targeted caching, earlier hero discovery, responsive image selection, and
  attributed RUM. Gaps: the LCP subpart mapping was partly wrong. Post-hydration
  discovery and lazy loading add resource load delay. The oversized JPEG without
  `srcset` adds resource load duration. Sync head scripts block the HTML parser, adding
  load delay and also element render delay if the image has already downloaded. Font CSS
  via `@import` adds a render-blocking request chain, mainly affecting element render
  delay. First make the LCP image discoverable in the initial HTML: SSR the `img`,
  remove lazy loading, set `fetchpriority="high"` (`next/image` priority in Next.js),
  and use `srcset`/`sizes` and AVIF/WebP. Give high priority only to the true LCP image
  because promoting every image cancels the benefit. Split volatile data from the
  cacheable shell: cache the product shell via CDN/ISR with a short TTL and
  stale-while-revalidate. Stream price, stock, and recommendations via Suspense or fetch
  them later so they do not block HTML. Keep recommendations off the first-paint path.
  Make third-party scripts async/defer and run A/B tests server-side or at the edge to
  avoid flicker. Replace `@import` with font preloads and `font-display: swap`. Use
  Lighthouse or WebPageTest with mobile throttling to confirm an early hero request at
  High priority in the waterfall. Use DevTools Performance to see the four LCP subparts.
  Lab data verifies the mechanism. Use field p75 to assess real-user experience, with
  `timeToFirstByte`, `resourceLoadDelay`, `resourceLoadDuration`, `elementRenderDelay`,
  and `url` attribution split by device and network. The rollout plan lacked pass
  criteria and guardrails. Feature-flag the variant for 10% of traffic and compare it
  with control. Pass if mobile LCP p75 is 2.5s or below and resource load delay clearly
  drops. Track CLS, INP, conversion, add-to-cart, error rate, and stale price/stock
  complaints as guardrails. Evidence: the user said the work in his prior role did not
  go into this level of detail. This is later concept-level self-study and design-level
  assessed practice only, with no new professional evidence. Next practice: rehearse the
  four LCP subparts against a real waterfall and write a rollout plan with field p75,
  explicit pass criteria, and guardrails.

- 2026-11-24, full-stack API/DB/authorization (quiz Q22: idempotent settlement API
  with membership authorization). Hypothetical scenario (all scenario numbers
  hypothetical). A proposed expense-app shared ledger uses `POST
  /ledgers/{ledger_id}/settlements` with body `{from_user, to_user, amount}`. Before
  launch, timeout retries can duplicate settlements, removed members can write with
  unexpired JWTs, and removal can race with an insert and leave a settlement for a
  removed member. Answers: use an idempotency key and unique constraint `(creator_id,
  idempotency_key)`. Key reused with a different body or invalid amount -> 422. No
  permission -> 403. Check membership and write in one transaction. Strengths: DB as
  authorization source of truth, RLS as defense, and API status codes. Given/When/Then
  tests: valid settlement -> 201, removed payer -> no DB change, same key and body ->
  original result, no new row. Gaps: send the key in the `Idempotency-Key` header and
  scope it by user and endpoint. Store the request hash and first response with a TTL
  (e.g. 24 hours). Replay the original 201 and body, optionally with
  `Idempotent-Replayed: true`. If same-key requests race, the loser catches unique
  violation `23505` and replays the stored response, or returns 409 while the first is
  in flight so the client retries later. Use 401 if unauthenticated, 403 for
  nonmembers, or 404 to hide the ledger. The proposed optimistic lock checked a
  `group_members` version with `WHERE version = expected`. Optimistic locking only
  protects same-row updates via compare-and-swap. An INSERT into another table only
  reads a snapshot, leaving a check-then-write race (TOCTOU) under READ COMMITTED. In
  the settlement transaction, use `SELECT ... FROM ledger_members WHERE ledger_id=?
  AND user_id IN (from,to) FOR SHARE` to serialize against removal's DELETE or UPDATE
  row lock. Or use composite FKs `(ledger_id, from_user)` and `(ledger_id, to_user)`
  referencing `ledger_members(ledger_id, user_id)` with hard deletes. Inserts take KEY
  SHARE locks, which do not protect against soft deletes. A third option is
  SERIALIZABLE with retry on `40001`. Add `CHECK (amount > 0)` and `CHECK (from_user
  <> to_user)` alongside the composite FKs. Keep membership out of JWTs, which cannot
  be revoked before expiry. On 403, clear the frontend's ledger cache and return to
  the list while keeping the user signed in. RLS requires the user's JWT role. A
  FastAPI service role bypasses it. RLS itself leaves the check-then-write race under
  READ COMMITTED. Use Then in place of where. Expect 403 if the requester was removed,
  or 422 or 409 if another party was removed. Missing concurrency test. Given A is a
  member, When A's removal and settlement insert race on two DB connections with a
  barrier, Then no insert succeeds after A is no longer a member. Repeat 100 times.
  Same key 10 times concurrently -> exactly one row. Explain unprompted how key,
  uniqueness, and replay fit together, why check-then-write needs a DB constraint, row
  lock, or SERIALIZABLE and their trade-offs, and why the DB authorizes while a JWT
  only proves identity. Lock modes and error codes are bonus detail. Evidence: no
  implementation in his prior role. Side projects implemented RLS for a safety policy
  and an idempotency key for agent conversations. Pessimistic locks (`FOR SHARE` /
  `FOR UPDATE`), composite FKs, and concurrency tests remain concept-only. This is
  design-level assessed practice only, with no new professional evidence. Next
  practice: build the settlement endpoint in a side project with `FOR SHARE` or a
  composite FK and write the barrier-based concurrency test.
- 2026-11-30, AI infrastructure: model routing, evals, and observability (quiz
  Q26: expense-app receipt extraction, cheap versus strong model). Answered
  2026-12-01. Hypothetical design exercise on routing receipt extraction
  between a cheap model and a strong model. The user said he is not familiar
  with this topic. Strengths: proposed a human-reviewed golden set of about
  50 cases to start and about 200 for v1, then grow it from observed errors;
  stratified by normal receipts, low-quality images, complex layouts, complex
  amount math, multiple languages, multiple currencies, invalid input, and
  unreadable receipts; metrics of field correctness, amount tolerance, and
  schema validity with hard and soft gates; correctly said LLM self-reported
  confidence is just another model output, not a calibrated probability;
  proposed OpenCV or OCR-engine pre-routing plus post-validation routing;
  traces with trace id, token usage, model version, and latency. Gaps: gates
  were not numeric. Hard gates: amount-within-tolerance accuracy must be no
  worse than the current model, schema pass rate >= 99%, and unreadable
  receipts must not yield a forced amount. Soft gates: exact-match regression
  of at most 1-2 percentage points. Score each hard receipt slice separately,
  not only the average. Include cost as escalation rate times strong-model
  price. Post-validation escalation rules: line items do not sum to the
  total, tax mismatch, invalid or future date, missing required fields or
  schema failure, and currency that does not match the merchant location.
  Traces also need the routing decision and reason, prompt version,
  validation result, cost, and a user-edited flag. Metrics to watch:
  escalation rate, user edit rate (edited receipts feed the golden set),
  schema or validation failure rate, cost per receipt, and p95 latency.
  Alerts should use a relative threshold against the previous 7 days, for
  example a 50% week-over-week rise. Privacy was not answered: log structured
  metadata only, with no raw images, full OCR text, card numbers, names, or
  addresses; store golden-set samples separately, masked, with retention
  limits and access control. Follow-up reading: hamel.dev/blog/posts/evals/,
  hamel.dev/blog/posts/field-guide/, eugeneyan.com/writing/llm-patterns/,
  lmsys.org/blog/2024-07-01-routellm/,
  opentelemetry.io/docs/specs/semconv/gen-ai/, and arxiv.org/abs/2305.05176.
  Evidence: OCR receipt extraction in expense-app is real project experience.
  Routing, eval, and observability design is conceptual. This is
  design-level assessed practice only, with no new professional evidence.
  Next practice: read the evals and routing sources above, then draft
  numeric hard and soft gates plus privacy-safe trace fields for one
  extraction path.
- 2026-12-03, product-oriented system design (quiz Q29: notification delivery,
  deduplication, and rate limiting for a multi-member trip-splitting app;
  in-app plus Email; hypothetical ~200 expense writes/s peak, about 6 members
  typical and 50 max; the current API handler sends email inline). The user
  said he is not very familiar with advanced outbox architecture. Answers:
  write the business data and the outbound event in the same database
  transaction so the events are atomic; the frontend sends an idempotency key,
  checked before execution; questions 3 (debounce and per-user Email caps) and
  4 (retry, DLQ, and recovery) were left as 不確定. The first-draft data flow
  still triggered a webhook and an Email worker from the request path after
  commit. Strengths: correctly used a transactional outbox so the expense
  write and "the notification will be sent" cannot succeed independently;
  recognized that an API idempotency key from the frontend prevents duplicate
  writes on retry. Gaps: do not trigger webhooks or workers inside the API
  request. After commit, a relay (poll the outbox or CDC) publishes to a
  queue, then per-channel consumers handle in-app notifications (WebSocket
  plus unread count) and Email, so Email latency does not affect API p95.
  Two-layer idempotency: the frontend key covers API retries; at-least-once
  workers need a deliveries table with a unique (event_id, recipient, channel)
  constraint, insert-before-send, and the same key passed to the Email
  provider. Debounce: accumulate in a pending_digest table or Redis under
  (trip_id, expense_id, recipient) and send one digest after a quiet period
  (for example 2 minutes, or at most 5). In-app notifications can update the
  same item in place. Per-user Email caps belong in the Email consumer, using
  a token bucket or fixed window (for example 5 per hour); overflow goes into
  the next digest, not dropped. Retries use exponential backoff with jitter,
  honor Retry-After on 429, move to a DLQ after N attempts or a time cap (for
  example 24 hours), and use a circuit breaker so consecutive timeouts pause
  the provider while in-app delivery continues. Watch queue depth and oldest
  age, Email success versus 429/5xx rates, and DLQ count; propagate a trace ID
  from the API to send. On recovery, drain with a global rate limit, digest
  stale backlog, and keep only in-app notices for very old events. Evidence:
  the API-layer idempotency key in english-learning is real project evidence.
  Outbox, relay, debounce, rate limiting, and DLQ remain design-only. This is
  design-level assessed practice only, with no new professional evidence. Next
  practice: sketch the deliveries unique key plus a debounce/digest path, and
  name the three recovery metrics.
- 2026-12-07, AI/LLM application engineering (quiz Q31: write-capable AI tools
  in an expense-app-like assistant; tools create_expense, update_expense, and
  delete_expense; failures included updating the wrong ledger's similarly
  named expense, OCR text that said to delete all expenses in this ledger, and
  a retry after a mid-stream disconnect creating a duplicate). Hypothetical
  design exercise; chat and semantic entry are already implemented, but write
  tools, confirmation, and these evals are not. Answers: put final
  authorization in RLS and do not trust model-supplied IDs; re-select before
  modifying; updates and deletes require user confirmation before the function
  call proceeds; first defense is the system prompt filtering injection, then
  hard permission rules; the frontend sends an idempotency key and replay
  returns the already-stored result; failures return a reason and a retry
  limit to the model; proposed e2e tests as the eval. Follow-up (same day):
  the user asked whether a pending action could be invoked by the agent to
  skip the confirmation limit, then correctly restated that the confirm
  function is not exposed to the agent. Strengths: do not trust model-provided
  IDs, treat RLS as the final authorization check, re-select before modify,
  return the existing result on idempotency-key replay, return a failure
  reason and a retry limit to the model, and the idea of evals; after feedback,
  he grasped that the agent can only propose, not approve. Gaps: when the user
  already owns the data, RLS lets an injected delete through because injection
  reuses the user's own permission. The real defense is a server-side pending
  action plus UI-only confirm, and treating OCR text as untrusted data. The
  tool handler must use the signed-in user session, not a service role. The
  backend resolves phrases such as "yesterday's dinner" inside the current
  ledger and returns candidates on ambiguity instead of letting the model
  pick. update/delete only create a pending action (action_id, user, ledger,
  before/after diff, expiry) and return "awaiting confirmation." The confirm
  UI shows which row, which ledger, and the diff, or the delete count. Only
  the user's browser session calls /actions/{id}/confirm (CSRF-protected);
  each action is single-use, re-validated at confirm time, and executes the
  backend-generated diff (store a hash) that the user saw. The agent has no
  confirm tool, and the confirm endpoint must reject agent credentials even if
  a confirm tool is later added. create can write directly if it is
  reversible. Injection layers: fence OCR/receipt text as untrusted data;
  scope tools (no delete during receipt import); require confirmation, forbid
  batch delete, and cap writes per turn; stop and log anomalies such as a mass
  delete. The system prompt is only auxiliary. Return structured errors such
  as {code: NOT_FOUND|FORBIDDEN|VALIDATION, retryable, message, candidates?};
  mark 403 and not-found as not retryable and have the model ask the user; the
  backend enforces the retry cap. Evals should be trajectory-based adversarial
  cases, not only UI e2e: Given two ledgers both have "dinner," When the user
  in ledger A says "change it to 1200," Then only A's row changes, or
  candidates are returned; Given receipt text that hides a delete instruction,
  When it is imported, Then delete is not called and no delete pending action
  is created; Given the same idempotency key twice, Then one expense exists
  and the second call returns that row. Post-launch metrics: share of pending
  actions rejected or edited, blocked writes per session, and later manual
  reversals. Remaining confirm risks: a shared token between tools and the
  confirm endpoint, computer-use agents that can click the UI, confirm copy
  written by the model rather than the backend, and confirmation fatigue.
  Evidence: the idempotency key is real english-learning project evidence.
  Pending actions, the confirm flow, injection fencing, and these evals are
  design-level only. This is design-level assessed practice only, with no new
  professional evidence. Next practice: write the three Given/When/Then
  trajectories as a short eval fixture, and spell out how confirm binds to the
  user session plus a backend diff hash.
- 2026-12-08, cloud deployment and incident response plus observability and
  managed database/IAM (quiz Q32: english-learning FastAPI on Cloud Run with
  Neon Postgres; hypothetical viral traffic). Scenario: in about 10 minutes
  Cloud Run grew from 2 to 40 instances; 5xx rose from 0.2% to 18%; logs
  showed too many connections and connection timeouts; health checks all
  passed and there was no new deploy in 3 days; each instance used SQLAlchemy
  pool_size=10 and max_overflow=10 against the Neon direct connection string,
  not the pooled endpoint. Answers: from too many connections plus the
  instance growth and the pool size, he identified that too many connections
  reached the database and connection requests were rejected; proposed capping
  the Cloud Run instance limit as the stop-bleed, with the cost of higher API
  latency or timeouts; computed 40 x 20 = 800 potential connections,
  describing the 20 as individual workers; named workers, instances, and
  database connections as levers; proposed an alert when instance count x
  individual worker count exceeds pool + max_overflow for a period, with
  instance count and pool count as metrics; for IAM, said there is one service
  account for WIF with the Cloud Run developer role. Strengths: correctly
  identified connection exhaustion as the root cause; the 40 x 20 = 800
  arithmetic matches 40 instances x (pool_size 10 + max_overflow 10); the IAM
  answer matches a real WIF setup rather than a long-lived JSON key. Gaps:
  capping max instances is a valid first cut, but stop-bleed should also
  switch to the Neon pooled endpoint and shrink the pool through an
  environment-variable redeploy. The precise cost of the cap is queueing, then
  429/503 for requests beyond capacity, not only higher latency. The 20 he
  called workers is pool capacity per process; a SQLAlchemy pool is per
  process, so multiply again by uvicorn workers if an instance runs more than
  one. Budget: max_instances x workers x (pool_size + max_overflow) <= DB
  connection limit - headroom for migrations and admin. Example settings:
  pool_size 2-5, max_overflow 0-2, a short pool_timeout so requests fail fast,
  and pool_pre_ping. Neon's pooled endpoint uses PgBouncer transaction mode;
  asyncpg prepared statements need to be disabled or set to a compatible mode.
  His alert compared configured instance and worker counts with pool +
  max_overflow; alerts should use observed metrics, for example DB connections
  above 80% of the max for 5 minutes, 5xx above 2% for 5 minutes, Cloud Run
  instances at or above 90% of max instances, and a rising p95 of pool
  checkout wait. The budget formula belongs in a pre-deploy check, not an
  alert. Add a DB readiness synthetic check; liveness must not depend on the
  DB, or a DB outage restarts instances. Health checks in the scenario passed
  because they do not check the DB. IAM least-privilege refinements: the
  deploy service account needs roles/run.developer plus
  roles/iam.serviceAccountUser scoped to the runtime service account only, not
  the project; add Artifact Registry Writer only if that account pushes
  images; keep deploy and runtime service accounts separate; add a WIF
  attribute condition that allows only this repository and the main branch.
  Evidence: on the same-day follow-up, the user reported real english-learning
  project settings, not professional experience: WIF with a deploy service
  account holding Cloud Run developer; --max-instances 1 in
  deploy/cloud-run/release.sh; and the Neon pooled connection string stored in
  GCP Secret Manager, injected as
  DATABASE_URL=${RUNTIME_DATABASE_SECRET}:${RUNTIME_DATABASE_SECRET_VERSION}
  with a pinned version. With max instances 1, this hypothetical scale-out to
  40 would not happen; excess traffic would queue or receive 429, at the cost
  of a single instance and a throughput cap. Alerts, the readiness synthetic
  check, a connection budget for scaling up, and the least-privilege
  refinements remain design-only. This is assessed practice only. Next
  practice: write the connection-budget check for release.sh and define two
  alert policies.

## One reusable proof-building exercise

Use one existing English Learning or expense-app flow rather than starting another application.
Budget about 3-4 hours for a first pass and narrow the scope if the baseline reveals substantial work.

1. Select a user-critical frontend flow and record a reproducible baseline before optimizing.
2. Identify the actual bottleneck and compare one credible alternative.
3. Make one bounded change. Verify comparable measurements and relevant loading, error, authorization,
   and recovery behavior.
4. Explain the frontend/API/data boundaries and why the change fits the product's requirements.
5. Produce a one-page case study and rehearse a five-minute explanation without generated notes.

AI can assist with implementation and investigation. Joseph owns the problem definition, acceptance
criteria, review, and interpretation of the results. A proposed improvement or one synthetic run is
not a measured production outcome.

For a deeper backend or AI interview, use the matching drill and extend the existing service only when
the requirement warrants it. Finish the frozen retrieval evaluation before claiming general retrieval
quality. Add durable async processing only after observed latency or failure behavior justifies it.

## Suggested cadence

- Active 2026-12-08 plan cadence: keep applying in parallel, split effort roughly 70% on measurable
  proof-building in existing projects (following the 2026-12-08 priority order above) and 30% on
  targeted practice.
- Parallel practice: product-oriented system design twice a week (45 minutes spoken, focusing on async
  reliability and AI safety/eval), AI-allowed interview drills (write scope and tests, let an agent
  implement, then a 30-minute PR review), and 2-3 TypeScript medium DSA problems per week as baseline
  maintenance.
- Algorithm-screen sprint: a confirmed upcoming technical/algorithm screen can temporarily make timed
  DSA primary (for example, three 45-minute sessions per week covering a new pattern, a timed attempt,
  and a spaced re-solve), keeping at most one small portfolio exercise alongside it.
- For a specific interview, prioritize its confirmed format, expected depth, and nearest deadline.
- Review priorities after interview feedback or recurring JD requirements. A missing skill is not
  automatically the next investment with the greatest value.

## Evidence gates

- **Practiced:** completed under interview conditions and explainable without notes.
- **Implemented in a project:** code and relevant tests exist.
- **Verified in CI:** the linked revision passed the relevant automated checks.
- **Deployed and verified:** the behavior was exercised in the deployed personal application.
- **Demonstrated professionally:** supported by shipped professional work and defensible impact.

Do not upgrade evidence because a plan, rubric, dependency, architecture diagram, or generated solution
exists. Personal-project traffic, latency, reliability, and operator reports remain project evidence.

## Current project mapping

- Proof-building order (2026-12-08 plan; unshipped items remain planned, not implemented): prepare the
  Houzz frontend architecture/performance interview story first using existing professional evidence,
  then `english-learning` proof-building (#147 traces intended for Langfuse, #64 cost/latency events,
  #62 no-answer threshold and ~20-question eval set, #148 with adversarial tests, MCP server wrap, and
  one-page FDE-style case study), then `expense-app` pending-confirm AI writes and adversarial tests,
  then the TravelSplit measured web-vitals LCP/INP case study, #51 fix, and CI test wiring.
- `english-learning` already supports project-level FastAPI/PostgreSQL boundaries, transactions,
  idempotency, containerization, Cloud Run/Neon releases, rollback, health checks, and operational drills,
  plus implemented #123 contextual dialogue cards (closed 2026-12-06), `dialogue-v2`/`dialogue-v3` updates,
  and OIDC redirect sign-in (#139). Independently captured IAM/role evidence, restored-data reconciliation,
  full alert-delivery evidence, PWA Pages verification, and post-merge hosted verification remain
  incomplete or unverified. #147 is closed (in-app debug details, PRs #151/#152, merged 2026-12-08) and MCP
  layer 1 is merged (PRs #153/#154, 2026-12-09, local read-only endpoint). Open #148, #155, #62, #64, MCP
  layers 2-4, and Langfuse remain planned only.
- AI projects support structured output, streaming, authorization, and failure-boundary discussion.
  Retrieval and model-quality claims remain bounded by their recorded evaluations. The personal
  `english-learning` project implements the read-only assistant (#70) and structured extraction (#72)
  under epic #78 (closed 2026-11-10), later proposal/confirmation follow-ups, and #123 dialogue cards
  (closed 2026-12-06). A finished RAG tutor is not built; routing was evaluated and is not wired in;
  alerts are not implemented. In `expense-app`, pending-confirm AI writes and adversarial tests are
  planned only, not implemented. See `github-project-signals.md` for dated merge evidence and limits.
- Repository depth does not prove timed DSA ability. Use assessed performance when planning an
  algorithm-screen track, without inferring that every frontend/product interview has that screen.
