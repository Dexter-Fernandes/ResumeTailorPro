# CV Repository -- Dexter Fernandes

Working repo for tailoring CVs to computer vision, robotics, perception and edge ML roles.

## File map

One directory per application track: `CV/`, `Robotics/`, `LLM/`, `SLAM/`, `Software/`,
`PLC/`. A track holds its CV and cover letter outputs; the workflow picks the track from
the listing. Everything else is shared at the repo root. Work from the repo root; paths
below are relative to it.

| Path | Role |
|---|---|
| `Dexter_Fernandes_Master_CV.md` | Single source of truth for all roles, dates, metrics, projects, skills, contact details. Shared across tracks |
| `Dexter_Fernandes_Resume_template_0.html` | Shared across tracks. The CV format used when asked for template 0. Structure and CSS are fixed |
| `Dexter_Fernandes_Resume_template_1.html` | Shared across tracks. The default CV format. Structure and CSS are fixed |
| `Dexter_Fernandes_Resume_template_2.html` | Shared across tracks. The short CV format (1 to 1.25 pages) used when asked for template 2; pairs with cover letter `_1`. Structure and CSS are fixed |
| `Dexter_Fernandes_Cover_Letter_template_0.html` | Shared across tracks. The cover letter format paired with CV template `_0`. Structure and CSS are fixed |
| `Dexter_Fernandes_Cover_Letter_template_1.html` | Shared across tracks. The cover letter format paired with CV template `_1`. Structure and CSS are fixed |
| `<Track>/Resumes/HTML/` | The only place a tailored CV is written |
| `<Track>/Cover Letters/HTML/` | The only place a cover letter is written (optional Step 12, after the user approves the text) |
| `JDs/` | Every job listing, all tracks, as `<Position>_<Company>_<Location>.md`. Written at Step 1 |
| `.agents/skills/resume-tailor/SKILL.md` | The 12-step tailoring workflow. Read directly by Antigravity and Codex; `.claude/skills/resume-tailor` is a symlink to it for Claude Code |
| `.agents/skills/jd-fetch/SKILL.md` | LinkedIn JD fetcher into `JDs/`. Symlinked from `.claude/skills/jd-fetch` for Claude Code |
| `.agents/agents/cv-html-builder.md` | Step 10 HTML assembly subagent. Registered via `define_subagent` in Antigravity and loaded via `.claude/agents/cv-html-builder.md` symlink in Claude Code; only the skill may dispatch it |
| `.agents/hooks.json` | Antigravity lifecycle hooks (`PreToolUse`/`PostToolUse` via `guard.py`). `.claude/settings.json` and `SKILL.md` frontmatter cover Claude Code |

## Standing rules (apply to every task in this repo)

- UK English.
- Every candidate claim traces to `Dexter_Fernandes_Master_CV.md` or to an explicit factual addition the user supplies in-session. Never invent or exaggerate tools, metrics, titles, dates, employers, responsibilities, scale, outcomes or production experience.
- Never edit the master CV or the template unless explicitly asked. They are the source of truth. The one workflow exception: before the strategy is approved, a user-supplied experience bullet may be added to the master CV (see the skill's Flow control).
- Never add PLC or industrial-automation content to the master CV, even when asked to record a fact from a PLC application. `PLC/` still reads the root master and tailors from transferable experience only.
- Never redesign `Dexter_Fernandes_Resume_template_0.html`, `Dexter_Fernandes_Resume_template_1.html`, `Dexter_Fernandes_Resume_template_2.html`, `Dexter_Fernandes_Cover_Letter_template_0.html` or `Dexter_Fernandes_Cover_Letter_template_1.html`. Populate their existing slots only.
- Company facts come only from the job listing, the user, or verified research.
- No em dashes anywhere. Use a double hyphen or restructure the sentence.
- Keep explanations brief. Explain from first principles when a concept needs explaining.
- One clarifying question at a time. Never re-ask a fact already confirmed in-session.
- When trimming or editing `SKILL.md` or the builder agent, including for an over-engineering audit, keep every sentence that links two rules: in a prose spec, a cross-reference carries meaning. Before committing, check the Modes table against the step sections and report any contradiction.

## Workflow entry

To tailor a CV, supply the job listing, or ask directly (Antigravity invokes `resume-tailor`
automatically). In Claude Code, `/resume-tailor <listing>` also works; in Codex,
`$resume-tailor <listing>`. Every route invokes the `resume-tailor` skill. Do not improvise a
shorter path: the step gates exist to stop fabrication and premature drafting.
