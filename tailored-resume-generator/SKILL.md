---
name: tailored-resume-generator
description: Write or revise a resume for a specific job description, ATS keywords, career transition, or target role. Use for role-specific summaries, experience bullets, project selection, and multiple application versions.
---

# Tailored Resume Generator

Create a resume the candidate can defend in an interview. Match the requested language, scope, length, and output format. For a single bullet or section, return just that revision unless more is requested.

## Establish the sources

1. Use the supplied JD or read the linked posting. Separate required qualifications, preferred skills, and examples. If the posting is unavailable, use any supplied description and flag the limitation. Ask for missing details only when needed to tailor the requested content.
2. Start with the user's current resume and explicit corrections. Check relevant candidate files in the working directory before requesting background. Recognize both `github-project-signals.md` and the older `project-signals.md` name.
3. For the matching candidate, resolve these shared files relative to this skill as needed:
   - `references/resume-2026.md` for work history, dates, titles, education, and documented results.
   - `references/candidate-profile.md` for positioning, scope of ownership, and evidence levels.
   - `references/github-project-signals.md` for project implementation, verification, deployment, and known limits.
4. Keep different candidates separate. Never import the default candidate's background into someone else's resume. Explicit corrections supersede stale records. For unresolved conflicts, use the supported common ground or omit the disputed claim and flag it separately.

## Match claims to evidence

For each important JD requirement, identify the supporting source, the candidate's action, the scope, and any verified outcome. Distinguish direct experience, transferable work, and gaps. The JD supplies vocabulary only. Never use it as proof of experience.

| Evidence | Resume treatment |
| --- | --- |
| Professional work | Preserve employer, title, dates, contribution, and actual ownership. Distinguish team results from individual impact. |
| Verified personal project | Credit the implementation under Projects. Name its scope and verified behavior. Keep it separate from employment and professional tenure. |
| Merged or locally tested change | Describe implementation or tests at that scope. Require separate evidence for deployment, real users, adoption, and production outcomes. |
| Assessed practice or interview drills | Use for preparation advice only. Exclude from employment, project claims, and skills inferred solely from practice. |
| Planned work, open proposals, and unverified claims | Omit from the resume. For work in progress, include only the completed, supported portion. |
| Missing measurements | Describe the concrete change qualitatively. Never invent counts, percentages, time savings, scale, or dates. |

Check the most recent applicable status for each feature. A deployed application can contain newer changes that have only been tested locally. Passing fixture tests alone cannot establish live model quality. Avoid double-counting overlapping dates or equating total career length with years using a specific tool.

## Choose the emphasis

Select one angle per application based on actual responsibilities. Use only supported examples.

- **Frontend or product engineering**. Lead with product outcomes, UI architecture, performance, experimentation, and cross-functional delivery.
- **Full-stack**. Show the boundaries the candidate owned across UI, APIs, data, and authorization. Distinguish API integration, backend feature work, and operating a service.
- **AI applications**. Identify what the candidate implemented, how outputs were checked, and what ran locally or in production. Keep model integration, model training, and infrastructure ownership distinct.
- **QA, validation, or application engineering**. Prioritize root-cause investigation, test planning, release monitoring, rollout decisions, and stakeholder coordination. Use relevant firmware or hardware experience only when documented.
- **Other roles or career transitions**. Lead with transferable outcomes, preserve original job titles, and make the connection to the target responsibilities explicit.

## Draft and verify

1. Use concise Markdown by default. For a full resume, use conventional headings, plain bullets, reverse chronological experience, and relevant skills, education, and projects. Avoid tables, graphics, and contact details in headers or footers.
2. Put the strongest relevant evidence first. Write bullets around action, method, and supported result. Use the employer's terminology only where it accurately describes the work. Omit unsupported tools, qualifications, certifications, and seniority.
3. Trace each number, employer, date, technology, ownership verb, and outcome back to its source. Replace any unsupported detail with a narrower claim or remove it. State completed, supported scope affirmatively, and omit defensive disclaimers or negative self-caveats (e.g., "not enterprise production ownership", "Hosted behavior remains unverified", "not a finished RAG tutor", "not exposed to external clients", "operator-reported"). Keep internal notes, verification questions, material gaps, and private source paths in a separate note outside the resume.
4. Return the requested draft first. When useful, add a short separate note on material gaps or facts worth confirming. For multiple JDs, keep versions separate and facts consistent. Use `$jd-resume-fit-scorer` for requested scoring and `$markdown-resume-exporter` for requested file conversion.

## Example

Source evidence says a personal project added schema validation to a draft generator and passed local fixture tests. The JD asks for production reliability and measured accuracy.

Supported bullet under Projects:

- Implemented schema validation for generated drafts and tested it locally with fixture inputs.

Leave production usage and accuracy gains out of the resume until verified.

## Optional review modes

Review modes inspired by HireReady (MIT, https://github.com/Charliecl-Lau/HireReady).

### Audit bullets

Only when the user requests a bullet audit or review, return one row per bullet. Leave the resume unchanged.

| # | Original bullet (quoted exactly) | Likely recruiter read | Missing detail | Revision direction | Evidence-preserving rewrite | Question to confirm |
| --- | --- | --- | --- | --- | --- | --- |

Label each issue in Missing detail as qualification, presentation, or undocumented outcome. Support every rewrite with the references or supplied resume. Turn missing facts into questions and retain the original wording if no stronger claim is supported.

### Interview for missing evidence

When the references leave a bullet unclear, start with the gap that matters most for the target role. Ask one focused question per turn. As relevant, establish what the candidate personally contributed, the baseline, unit and period of a measured or estimated result, why a decision or pivot occurred, or whether deployment or adoption actually happened.

Briefly restate each answer for confirmation. Keep unconfirmed details out of the resume. Only if the user asks to record confirmed answers, follow `$managing-shared-references` to date entries and distinguish facts, evidence, and unverified claims.

### Explain priority revisions

After the tailored draft, when useful or requested, show up to five changes in priority order outside the resume. Cite the supporting resume section or reference for each change. Keep gaps and confirmation questions separate.

| Before | After | Why it helps for this JD | Evidence source |
| --- | --- | --- | --- |
