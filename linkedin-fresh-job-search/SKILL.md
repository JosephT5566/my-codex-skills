---
name: linkedin-fresh-job-search
description: LinkedIn-first fresh job-search and application-prioritization workflow with optional CakeResume coverage for Taiwan roles. Use when the user asks to identify newly posted high-probability roles, decide which jobs deserve limited application time, rank jobs by interview likelihood and career upside, identify market skill signals, create a job-search sheet, or run a daily job-search workflow using LinkedIn, CakeResume, and Chrome.
---

# LinkedIn Fresh Job Search

Use this skill as a lightweight personal recruiter and career coach. Prioritize jobs where the user can apply before applicant volume builds up, then identify up to five roles most deserving of limited application time. Optimize for interview probability, career growth, and market awareness, not raw job count. LinkedIn is the primary source; CakeResume is a supplemental Taiwan-focused source.

Do not add searches, open extra job pages, browse company websites, or introduce research steps for scoring or coaching. Derive all recommendations from information already collected during the normal search workflow and, when available, existing historical tracker outputs.

## Run Modes

Choose the lightest mode that satisfies the request.

### Daily Light Run

Use this by default when the user asks for today's jobs or does not specify depth.

- Use four core LinkedIn queries plus at most one rotating query. Count distinct query strings once across freshness windows.
- Count a unique direct posting as qualified only if it passes the freshness and eligibility screens, has urgency `Apply Today` or `Maybe`, and is tiered `Target` or `Strong Fit`. Apply this definition in both modes.
- Aim to screen 10 roles. Stop at 10 qualified roles or 15 direct postings across all sources and windows, whichever comes first.
- Update one dated tracker tab. If today's tab already exists, update it rather than creating a duplicate.

### Deep Search Run

Use when the user explicitly requests a comprehensive search, comparison across sources, or a weekly refresh.

- Search LinkedIn across primary, adjacent, and APAC-remote families.
- Expand from past 24 hours to past 3 days.
- Search CakeResume even when the LinkedIn pool is sufficient.
- Target 15-25 screened roles and refresh stale role-priority assumptions.
- Run this at most once or twice per week unless the user explicitly requests otherwise.

## Core Policy

- Treat **Past 24 hours** as the first-pass search window.
- The **Past 3 days** window is conditional in Daily Light and required in Deep Search.
- Ignore postings older than 3 days unless the user explicitly asks, the fit is exceptional, or there is a referral/recruiter path.
- Explain that LinkedIn result counts are noisy search-volume indicators, not counts of perfect-fit jobs.
- Complete the LinkedIn first pass before searching CakeResume.
- Use CakeResume to supplement a thin LinkedIn pool, discover Taiwan-local employers, or find roles not present on LinkedIn. Do not let CakeResume displace stronger fresh LinkedIn matches.
- Treat CakeResume listings without a verifiable posted or updated date as `Freshness unknown`. Keep these in a separate unverified list at most as `Maybe`. Exclude them from qualified counts, the shortlist, and saved leads.

## Workflow

1. Establish candidate profile signal.
   - Prefer the user's resume, LinkedIn profile, or stated background.
   - If available, read `references/candidate-profile.md` for a compact maintained profile snapshot and its evidence-calibration rules.
   - If available, read `references/job-search-sources.md` for the canonical tracking sheet or source links.
   - If available, read `references/github-project-signals.md` for side-project evidence that can strengthen fit notes and resume targeting.
   - Use the Chrome skill/plugin for live LinkedIn and CakeResume searching and for updates to the existing `2026 interview` Google Sheet because these workflows may depend on the user's logged-in browser account.
   - Keep this workflow browser-only. If Chrome cannot access the tracker, stop and report the Chrome blocker instead of creating or updating a replacement through another account.
   - Do not inspect cookies, local storage, passwords, or private session stores.
   - Use `references/career-targeting.md` for role priorities, application focus, and tie-breaks. If unavailable, use stated preferences and demonstrated strengths. Evaluate the actual responsibilities and transferable evidence rather than title alone.

2. Build target role searches.
   - Read Daily search coverage in `references/career-targeting.md` and Daily query choices in `references/linkedin-query-strategy.md`. Explicit role or location requests override defaults.
   - Daily Light: run one 24-hour query per core family before spending the direct-posting budget. Screen promising cards across families. Check the latest dated tracker tab before choosing an optional fifth query from an underrepresented adjacent family.
   - Deep Search: use the extended query inventory for primary, adjacent, and eligible remote roles. Select the smallest set that covers the requested scope.

3. Search sources, freshness windows, and geographies.
   - Read `references/linkedin-filters.md` for URL parameters and count interpretation. Run LinkedIn's 24-hour pass first. Deduplicate across queries, windows, and sources.
   - Daily Light: below 8 qualified roles, widen selected LinkedIn queries to 3 days. If still below 8, supplement with CakeResume. The shared 15-posting limit overrides both fallbacks. Never open more postings once the limit is reached.
   - Deep Search: always run the 3-day LinkedIn pass and then CakeResume, even at 8 or more qualified roles. The daily caps do not apply.
   - On CakeResume, reuse the highest-signal queries from this run.
   - In a Daily Light Run, use at most two CakeResume queries and stop when the combined qualified pool reaches 10 roles.
   - Prefer CakeResume listings with an explicit posted or updated time within 3 days. Record the displayed wording exactly.
   - If CakeResume exposes no reliable date, record `Freshness unknown` and rank conservatively.
   - Open and screen the direct CakeResume job page. Do not use a generic search-results URL for a selected lead.
   - Deduplicate by normalized company name plus role title. When the same opening appears on LinkedIn and CakeResume, keep one row and prefer the source with clearer freshness, applicant-volume, recruiter, or application-path signals. LinkedIn remains the default canonical source when signals are otherwise equal.
   - Use the current geography and employer preferences from `references/career-targeting.md`. Apply the tracker freshness rules in `references/job-search-sources.md` before saving leads. Include eligible remote opportunities within the mode's budget. Deep Search also covers APAC remote.
   - Treat United States-only remote searches as a selective stretch pool, not the default. Include US remote roles only when the posting is an unusually strong React/TypeScript/product-frontend match and does not require US work authorization, US payroll, or strict US-only location.
   - Keep location, remote, hybrid, and onsite preferences aligned with the user's profile or request.

4. Screen and rank.
   - Score fit over raw count. A smaller fresh search with high title/skill match can beat a larger noisy search.
   - Apply a two-stage screen:
     - Search-card screen: reject obvious wrong-discipline, wrong-location, old, or seniority-mismatch results without opening them.
     - Direct-posting screen: open only plausible leads to verify freshness, location, role scope, applicant signal, and direct URL.
   - Do not fully read every plausible description during discovery. Capture enough evidence to rank it, then reserve detailed JD analysis for roles marked `Apply Today`.
   - Apply the evidence levels in `references/candidate-profile.md`. Do not boost fit merely because an interview rubric covers a JD requirement; require professional, project, or assessed-practice evidence appropriate to the claim.
   - Deduplicate before opening more postings so repeated sponsored or cross-query results do not consume the screening budget.
   - Favor postings with:
     - exact or near-exact title match
     - React/TypeScript/frontend/product-web requirements
     - product engineering, full-stack product ownership, AI-product, LLM application, agent workflow, or developer-productivity scope
     - marketplace, e-commerce, search, CMS, experimentation, GraphQL, PostgreSQL/data modeling, authorization/RLS, observability, or AI-product overlap
     - product engineering, developer tooling, internal tooling, implementation, or solutions-engineering roles where React/TypeScript/web integration remains central
     - backend basics as role-appropriate evidence: API design, PostgreSQL/schema tradeoffs, authz/RLS, idempotency, async workflow, observability, security boundary, or production debugging
     - AI workflow evidence: structured output, tool calling, RAG, human-in-the-loop approval, evaluation datasets, tracing, retry/fallback, token/latency/cost control, or permission-aware data access
     - QA, validation, application engineering, field application, customer quality, or technical project roles where test planning, root-cause debugging, release quality, production issue investigation, external/customer communication, or cross-functional engineering coordination are central
     - ATE/software-test roles using C/C++/C#, .NET, REST/WebSockets, data acquisition, device communication, debugging, documentation, and cross-functional hardware/test/system collaboration
     - AI application or digital transformation roles focused on workflow design, AI use-case definition, enterprise application patterns, stakeholder communication, delivery quality, and practical product outcomes
     - mixed frontend/backend/AI roles where the backend depth is feature-level rather than deep platform ownership, especially when the work involves data access, auth boundaries, API contracts, evaluations, and user-facing AI workflows
     - posted within 24 hours
     - low applicant count
     - explicit recent posted or updated time on CakeResume
     - remote eligibility for Taiwan/APAC/global candidates when outside Taiwan
     - active recruiter, alumni, shared connections, or direct hiring-manager signal
   - Penalize:
     - pure ML/data/AI research roles when the user's proof is frontend/product
     - backend/platform/infra roles unless clearly product-facing, frontend-heavy, developer-tooling-oriented, or realistic for backend feature ownership rather than service/platform ownership
     - AI Agent Engineer postings that are actually ML research, model training, GPU/model-serving infrastructure, or deep distributed systems roles rather than product-agent, tool-calling, evaluation, or workflow roles
     - generic `Harness Engineer` or `Loop Engineer` matches unless the posting clearly means AI agent harnesses, evaluation loops, coding-agent workflows, or developer tools. Reject wire harness, hardware-in-the-loop, and software-in-the-loop noise by default.
     - solutions, implementation, or TPM roles that are mostly account management, project coordination, or support without meaningful technical/product-building scope
     - manual QA roles focused mainly on repetitive scripted testing without technical debugging, automation, release ownership, or engineering coordination
     - semiconductor validation or customer quality roles requiring deep device physics, wafer process ownership, or hardware lab specialization without a software/application bridge
     - principal/staff application roles requiring 10+ years of deep semiconductor power-electronics expertise, SiC/GaN device mastery, circuit design, PCB layout, or lab-heavy power validation
     - cybersecurity testing roles requiring penetration-testing specialization, IEC 62443/RED/CRA ownership, OSCP/CPENT-style credentials, or security domain depth unless the user explicitly targets cybersecurity
     - technical project roles dominated by industrial automation project delivery, process-industry site management, heavy travel, BOM/pre-sales support, or schedule/budget ownership with limited software/product-building scope
     - hardware/product-engineer roles that are not web product engineering
     - remote postings with unresolved location or payroll restrictions. Exclude confirmed ineligible roles.
     - postings older than 3 days
     - CakeResume listings with no visible freshness signal when enough verified-fresh roles are available
   - After screening, rank every reviewed role using only captured evidence across four dimensions:
     - `Skill Match`: React, TypeScript, GraphQL, frontend architecture, product engineering, web platform development, marketplaces, experimentation, production-scale systems, backend feature ownership, and applied AI workflow integration.
     - `Career Growth Match`: ownership, leadership, technical scope, seniority trajectory, product influence, backend/data judgment, AI-product capability, and cross-functional collaboration.
     - `Location Match`: eligibility and work arrangements against the current request and shared application focus. Treat optional preferences as bonuses.
     - `Company Quality Signals`: visible evidence in the posting or search results that the employer is product-led, SaaS-oriented, engineering-driven, or operating at meaningful scale. Do not research the company separately.
   - Apply the tie-breaks in `references/career-targeting.md`. A full-stack title alone adds no weight.
   - Use qualitative evidence rather than fabricated precision. Do not show a numeric score unless the user explicitly requests one.
   - Assign one opportunity tier:
     - `Target`: high career upside with strong engineering/product signals plus international, Europe-friendly, or remote-friendly exposure. Action: apply immediately, customize the resume, and seek a referral when a visible path exists.
     - `Strong Fit`: strong skill alignment, credible interview probability, good compensation potential, or relevant technical scope. Action: apply normally.
     - `Practice`: moderate alignment that is useful for interview practice or market calibration. Action: apply only if bandwidth allows.
     - `Skip`: weak fit, limited growth, location friction, or low interview probability. Action: do not apply.
   - Keep freshness labels separate from opportunity tiers:
     - `Apply Today`, `Maybe`, and `Skip` describe urgency and plausibility.
     - `Target`, `Strong Fit`, `Practice`, and `Skip` describe career priority.
   - Select up to five application priorities from qualified roles. List `Practice` separately and exclude it from the quota. Rank the shortlist by:
     1. plausible interview probability
     2. career upside
     3. freshness and applicant timing
     4. application effort required
   - Never pad the list. If fewer than five roles deserve an application, say so explicitly.

5. Produce the output.
   - Lead with `Today's Application Shortlist`, containing at most five roles in priority order.
   - For each recommended role, report:
     - `Company`
     - `Role`
     - `Tier`: `Target` or `Strong Fit`
     - `Why It Matches`: 2-4 concise evidence bullets
     - `Suggested Action`: one or more of `Apply today`, `Customize resume first`, or `Find referral`
     - source, freshness, location, and direct job URL
   - State which shortlisted roles deserve resume customization. Reserve customization for `Target` roles or roles where a specific JD requirement can be addressed with existing candidate evidence.
   - List remaining reviewed roles compactly by tier so the user can see what was deprioritized without receiving another long job list.
   - For a local sheet artifact, use the Spreadsheets skill to create an `.xlsx` with:
     - `Job Leads Summary`: company name, role title, role location, post date/age, ranking label, role family, fit notes, URL, status, next action
     - `Role Priorities`: rank, role target, interview probability, freshness rule, best queries, count, why it fits, action
     - one dated daily results tab per run, for example `2026-05-19 Results`
   - In the existing `2026 interview` Google Sheet, use Chrome to keep `Role Priorities` as an isolated reference tab and add a new dated search-result tab each day.
   - Before creating a dated tab, check whether `<YYYY-MM-DD> Results` already exists. Reuse and update it when present.
   - When updating the existing `2026 interview` Google Sheet, mirror the previous dated results tab's columns and formatting instead of imposing a new schema. The daily results tab should normally use:
     - `Search Date`
     - `Search Query`
     - `Freshness Filter`
     - `Result Count`
     - `Company Name`
     - `Role Title`
     - `Role Location`
     - `Post Date / Age`
     - `Ranking Label`
     - `Fit Notes`
     - `LinkedIn URL`
     - `Decision`
   - Preserve an existing daily-tab schema instead of adding columns solely for the new analysis. Put the top-five shortlist and coaching analysis in the written completion report or an existing summary area when one is available.
   - Keep daily-tab notes short and scannable. Put stable role-family context in `Role Priorities` or `Job Leads Summary`, not as an extra column in dated result tabs unless the sheet already has that column.
   - In screened job rows, paste the direct LinkedIn or CakeResume job-description URL, not the generic search-result URL. Search-result URLs are acceptable only for unscreened search-pool rows where no specific job has been selected yet.
   - Keep the existing `LinkedIn URL` column name for workbook compatibility even when a CakeResume URL is stored there. Prefix CakeResume search-query values with `CakeResume:` so the source remains unambiguous without changing the 12-column schema.
   - When using Chrome to update the sheet, claim an existing open tab titled `2026 interview` when available. Add or rename today's `<YYYY-MM-DD> Results` tab, and use the previous dated tab as the visual/template reference.
   - If Chrome paste shortcuts do not work in Google Sheets, use the Chrome-accessible sheet UI plus the system clipboard as needed, then verify visually that the data landed in the grid.

6. Produce coaching from reviewed evidence.
   - For Daily Light, use only the gap and homework sections for at most one recurring gap. For Deep Search or a weekly review, use all sections. Include additional sections on explicit request. Never open additional job pages for coaching.
   - `Market Gap Analysis`:
     - Identify only recurring requirements relevant to the candidate's target frontend/product career path that are less represented in the candidate profile.
     - Show at most three gaps.
     - For each gap report `Gap`, `Why it matters`, `Observed frequency`, and `Potential interview impact`.
     - Calculate observed frequency from the reviewed-job set when the evidence is countable, for example `4 of 10 reviewed jobs (40%)`. Otherwise use a bounded qualitative description such as `Repeated across several reviewed roles`; do not invent percentages.
     - Do not frame gaps as personal weaknesses.
   - `Homework Recommendations`:
     - Provide one practical recommendation per reported gap.
     - Report `Priority` (`High`, `Medium`, or `Low`), `Suggested learning topics`, `Suggested project or exercise`, `Estimated effort`, and `Interview relevance` (`High`, `Medium`, or `Low`).
     - Make exercises interview-oriented and reusable, such as a focused system-design walkthrough, architecture extension to an existing project, or concise implementation exercise. Avoid generic course lists.
     - After a recurring requirement appears in the reviewed set or a shortlisted role, use the conditional routing table in `references/career-targeting.md`. Read only the smallest matching drill; do not load the full drill library.
     - Treat an uncompleted drill as homework only. Upgrade readiness only after observed performance supports it.
   - `Engineering Lifecycle Coaching`:
     - When a reviewed requirement or the user's request concerns high-level delivery practice, read only the smallest matching reference below. Do not load the full lifecycle library by default.
       - Overall engineering-lifecycle gap summary, learning sequence, or readiness update: `references/engineering-lifecycle/engineering-lifecycle-learning-plan.md`
       - SDLC, end-to-end feature ownership, engineering process, or release lifecycle: `references/engineering-lifecycle/software-delivery-lifecycle.md`
       - Test strategy, test layers, coverage, test automation, accessibility, performance testing, or flaky tests: `references/engineering-lifecycle/testing-strategy.md`
       - CI/CD, GitHub Actions, GitOps, build artifacts, release strategies, feature flags, migrations, or rollback: `references/engineering-lifecycle/cicd-and-release-strategy.md`
       - DevOps principles, shared ownership, developer productivity, platform-team boundaries, DORA metrics, or postmortems: `references/engineering-lifecycle/devops-and-team-ownership.md`
       - Observability, monitoring, SLOs, alerts, incidents, backup/restore, capacity, or on-call: `references/engineering-lifecycle/production-operations-and-observability.md`
       - Docker, containers, Cloud Run, Kubernetes, orchestration, probes, resources, networking, or autoscaling: `references/engineering-lifecycle/containers-cloud-run-and-kubernetes.md`
     - Use each reference's evidence map to calibrate the answer, but keep `references/candidate-profile.md` as the canonical evidence source when they differ.
     - Draw homework from the matching reference's `Learning and Proof Backlog`, prioritizing recurring target-role requirements and the smallest exercise that creates interview-usable evidence.
     - Do not treat conceptual knowledge, a reference file, or a one-time lab as professional production ownership.
   - `Interview Readiness`:
     - Assess `Frontend Engineering`, `Product Engineering`, `Backend Ownership`, `System Design`, `Cloud Infrastructure`, `AI / LLM Knowledge`, and `Leadership & Collaboration`.
     - For `Backend Ownership`, distinguish API consumer, API integrator, API designer, backend feature owner, service/system owner, and platform/infrastructure owner. Use the current calibrated default in `references/candidate-profile.md` and `references/career-targeting.md`; do not infer service/system ownership from project implementation or completed practice alone.
     - For each category report `Current Assessment` (`Strong`, `Good`, or `Needs Improvement`), `Reasoning`, and `Suggested Next Step`.
     - State whether backend/system-design reasoning is supported by professional evidence, project implementation, assessed practice, or preparation material only when that distinction affects the recommendation.
     - Base reasoning on the candidate profile plus requirements observed in this run. Use `Good` rather than overclaiming when evidence is incomplete.
   - `Career Signal Watch`:
     - Use only historical outputs already available in the tracker or supplied by the user.
     - Report a trend only when the same directional signal appears across at least three distinct runs. Examples include increasing AI requirements, Python frequency, system-design expectations, Europe opportunities, or decreasing remote availability.
     - State the runs or dates supporting each trend when available.
     - If fewer than three comparable runs exist or no trend is consistent, say `Insufficient history for a reliable trend` and omit speculation.

## Ranking Labels

- `Apply Today`: fresh, strong title/skill fit, plausible interview path.
- `Maybe`: fresh but noisy, partial fit, or broader role.
- `Skip`: older than 3 days, poor fit, wrong discipline, or high-friction with weak match.

## Opportunity Tiers

- `Target`: highest priority for career upside and fit; customize the resume and pursue a referral when practical.
- `Strong Fit`: credible interview opportunity with strong alignment; apply normally.
- `Practice`: useful for interview practice or market calibration; apply only with spare bandwidth.
- `Skip`: do not invest application time.

## Completion Report

- Both modes: lead with the shortlist, customization and material backend-depth notes, then separate practice opportunities and other reviewed roles. Report sources, mode, queries, direct postings screened, qualified roles found and saved, tracker status, and the reason for using or skipping CakeResume. Mention any budget cutoff.
- Daily Light: include at most one recurring market gap and one practical next step when supported. Omit the full readiness assessment and trend report unless requested.
- Deep Search or weekly review: include up to three recurring gaps, matching homework, seven readiness categories, and career signals or the insufficient-history note. Honor explicit requests for individual sections in either mode.
