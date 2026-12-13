# Decision Log

Record durable repo decisions here. Use reverse chronological order.

## 2026-12-08: Adopt Career-Direction Plan for Existing-Project Proofs and Parallel Applications

Decision: Joseph approved a career-direction plan with no new side project: allocate about 70% of effort to measurable proof-building features on existing projects and about 30% to targeted practice, while applying in parallel. Execution order is the Houzz frontend architecture/performance interview story first, then `english-learning` and `expense-app` proof-building, then a TravelSplit measured frontend case study.

Reasoning:

- Deepening existing projects produces concrete, verifiable interview evidence without diluting effort across another repository.
- Applying in parallel keeps active hiring momentum while evidence is built.

Implications:

- Canonical detail, application focus, and evidence boundaries live in `references/interview-readiness-priorities.md` and `references/career-targeting.md`.
- Treat all unshipped items in the plan as planned work, not completed evidence.

## 2026-10-23: Align Interview Coaching With Frontend and Product Targets

Decision: Default interview practice to frontend architecture/performance and product system design.
Use `references/interview-readiness-priorities.md` for preparation choices. Treat DSA as a primary track
when an algorithm screen is a current goal. Honor the user's language choice; TypeScript is a fluency default.

Reasoning:

- The old skill and UI prompt defaulted to backend ownership despite frontend/product positioning.
- The user's current request prioritizes transferable judgment and verified AI-assisted delivery.
- Unconditional DSA-first advice competed with the current frontend proof-building recommendation.

Implications:

- Keep advice and explanations separate from the one-question interview loop.
- Preserve explicit backend drills and professional/project/practice evidence boundaries.
- Keep personal training priorities in shared references and route the skill to them.
- Treat unfamiliar frameworks as training inputs, without assuming AI removes operational responsibilities.

## 2026-08-28: Keep Job Search Frontend-First While Expanding Full-stack Coverage

Decision: Keep Frontend Engineer and Senior Frontend Engineer as Joseph's first job-search priority. Treat Product Engineer and frontend-heavy Full-stack Engineer as the preferred growth lane, followed by frontend-centered AI Product roles.

Reasoning:

- Joseph's strongest professional evidence remains React/TypeScript product frontend, experimentation, product infrastructure, production debugging, and cross-functional delivery.
- Existing side projects support searching for feature-level full-stack work now, but do not establish professional backend service or platform ownership.
- The active `english-learning` training should strengthen full-stack ranking incrementally only when implementation and verification are recorded in its evidence ledger.

Implications:

- Daily job searches spend their first coverage on frontend and senior frontend queries.
- A full-stack title does not outrank a comparable frontend role unless substantial frontend ownership and better product or career scope are visible.
- Update shared candidate, targeting, project, and query references after verified training milestones without converting project evidence into professional production claims.

## 2026-08-02: Establish Repo Memory System

Decision: Add a root `AGENTS.md` plus `docs/memory/` files for durable repo memory.

Reasoning:

- Agents need a fast, repo-native orientation file before editing skills or references.
- The repo already uses `docs/` for documentation, so memory docs should live under `docs/memory/` instead of creating a competing top-level `doc/` directory.
- Shared personal context should remain in `references/`; memory docs should describe structure, conventions, and update rules.

Implications:

- Future durable repo knowledge should be captured in the smallest relevant `docs/memory/` file.
- Sensitive candidate facts should stay in `references/`, not `AGENTS.md`.
- Behavior-specific instructions still belong in the relevant `SKILL.md`.

## 2026-10-27: Rotate Daily Coaching Topics

Decision: Daily or periodic coaching quizzes rotate across categories and include product system design and AI infrastructure, instead of repeatedly deepening one category.

Reasoning:

- The user asked for varied topics and explicitly wanted system design and current AI infrastructure questions.

Implications:

- The rotation rules live in `references/interview-readiness-priorities.md`. As of 2026-12-13, `engineering-interview-coach` reads dated assessments separately from `references/interview-practice-log.md`.
- Quiz results are assessed practice, not professional or production evidence.
