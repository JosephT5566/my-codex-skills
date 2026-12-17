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
  Status update 2026-12-17 (from `origin/main` @ `78a1552`): #155 closed 2026-12-15 (PRs #156/#157);
  #158 MCP layer 3 pending proposals and in-app inbox merged (PRs #160-#163); #148 closed 2026-12-17
  (PR #164, with adversarial tests AT-1..AT-8); #143 closed (PR #159). Production API promotion of these
  merges is unverified. MCP layer 2 external access is specified in #165 (open, no `ai-ready`); layer 4 OAuth,
  #149 eval set, #62, #64, Langfuse, and the FDE case study remain not done.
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

Use `interview-practice-log.md` for dated assessments. For rotation, scan only recent dated
entry headers. Read individual entries when revisiting an answer or a recurring gap.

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
  layer 1 is merged (PRs #153/#154, 2026-12-09, local read-only endpoint). As of 2026-12-17, #148 and #155 are closed and MCP
  layer 3 is merged; #62, #64, MCP layers 2 (#165) and 4, and Langfuse remain planned only.
- AI projects support structured output, streaming, authorization, and failure-boundary discussion.
  Retrieval and model-quality claims remain bounded by their recorded evaluations. The personal
  `english-learning` project implements the read-only assistant (#70) and structured extraction (#72)
  under epic #78 (closed 2026-11-10), later proposal/confirmation follow-ups, and #123 dialogue cards
  (closed 2026-12-06). A finished RAG tutor is not built; routing was evaluated and is not wired in;
  alerts are not implemented. In `expense-app`, pending-confirm AI writes and adversarial tests are
  planned only, not implemented. See `github-project-signals.md` for dated merge evidence and limits.
- Repository depth does not prove timed DSA ability. Use assessed performance when planning an
  algorithm-screen track, without inferring that every frontend/product interview has that screen.
