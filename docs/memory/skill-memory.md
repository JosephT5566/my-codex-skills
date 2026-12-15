# Skill Memory

This file records the repo's active skill inventory and how the skills relate to each other.

## Active Skills

| Skill | Primary purpose | Key dependencies |
| --- | --- | --- |
| `engineering-interview-coach` | Adaptive frontend, product, DSA, backend, and AI-engineering interview coaching, preparation advice, and explanations. | Reads candidate profile and canonical interview priorities for default routing; uses career targeting, resume, project signals, and selected drills as needed. |
| `jd-resume-fit-scorer` | Recruiter-style JD/resume scoring with evidence mapping and ATS gaps. | Shows six category scores and independent hard screens. Reports only supported keyword gaps and red flags. |
| `linkedin-fresh-job-search` | Fresh LinkedIn-first job discovery and application prioritization. | Uses career targeting for daily coverage, query strategy for terms, and Chrome for search and tracking. Daily runs give brief coaching. Deep runs include readiness and trends. Practice roles stay outside the shortlist. |
| `markdown-resume-exporter` | Converts Markdown resumes or similar documents into PDF, DOCX, HTML, or text. | Resolves the helper relative to the skill. Stages outputs and prefers CSS-capable PDF engines when styled. Run `python3 -m unittest discover -s markdown-resume-exporter/tests` after changes. |
| `managing-shared-references` | Maintains canonical shared references and coordinates affected skill consumers. | Resolves the source repo, reads reference/skill memory, and inspects consumer paths and symlink configuration; does not require its own skill-local references link. |
| `tailored-resume-generator` | Tailors resumes to specific job descriptions. | Checks claims against the matching resume, profile, and project signals. Separates employment, implementation, and deployment. Excludes practice and plans from experience. |

## Cross-Skill Boundaries

- Resume writing belongs in `tailored-resume-generator`.
- Resume export mechanics belong in `markdown-resume-exporter`. Its optional `scripts/check_ats_text.py` compares extracted PDF or DOCX text with the Markdown source.
- Job fit scoring belongs in `jd-resume-fit-scorer`.
- Job discovery and prioritization belong in `linkedin-fresh-job-search`.
- Interview practice and answer evaluation belong in `engineering-interview-coach`.
- Shared source updates, reference reorganization, and consumer routing maintenance belong in `managing-shared-references`.

## Update Guidance

- When adding a new skill, add it to this inventory and decide whether it should use `references/`.
- If a skill needs shared references symlinked into its directory, update `SHARED_REFERENCE_SKILLS` in `scripts/symlink_skills.py`.
- Keep each `SKILL.md` reusable. Store personal facts in references and operational behavior in the skill file.
