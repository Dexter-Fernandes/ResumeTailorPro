# Setup

Antigravity is the primary harness here, with continuing support for Claude Code and Codex.
`GEMINI.md` holds the standing rules; `AGENTS.md` and `CLAUDE.md` are symlinks to it, so
every tool reads the same file. The canonical skills (`resume-tailor`, `jd-fetch`) live in
`.agents/skills/` and are symlinked into `.claude/skills/` for Claude Code. Codex reads
`.agents/skills/` directly and ignores the Antigravity and Claude-only parts (hooks,
subagent dispatch, tool pre-approval). Edit the real files, not the symlinks.

Lifecycle guards live in `.agents/hooks.json` (Antigravity) and in `SKILL.md` frontmatter +
`.claude/settings.json` (Claude Code); all invoke `.agents/skills/resume-tailor/guard.py`.
The Step 10 HTML builder spec lives in `.agents/agents/cv-html-builder.md` (symlinked into
`.claude/agents/`): Antigravity registers it with `define_subagent` and dispatches it on
`flash` via `invoke_subagent`, Claude Code runs Steps 1 to 9 on Opus at high effort and
dispatches `cv-html-builder` on Sonnet at medium effort, and Codex does every step itself.

## Layout

- `Dexter_Fernandes_Master_CV.md` -- the single master resume, shared by every track.
- `Dexter_Fernandes_Resume_template_1.html` -- the default output template;
  `Dexter_Fernandes_Resume_template_0.html` is used when the invocation asks for template 0,
  and the short (1 to 1.25 pages) `Dexter_Fernandes_Resume_template_2.html` for template 2.
- `CV/`, `Robotics/`, `LLM/`, `SLAM/`, `Software/`, `PLC/` -- one directory per track.
  Run the workflow from the repo root; it picks the track and writes the CV to
  `<Track>/Resumes/HTML/`.
- `JDs/` -- every saved job listing, all tracks, as `<Position>_<Company>_<Location>.md`.

## Running an application

```
<paste the job listing>                  # Antigravity (auto-activates resume-tailor)
/resume-tailor <paste the job listing>   # Claude Code
$resume-tailor <paste the job listing>   # Codex
```

or just paste a listing and ask for a tailored CV. Every route runs the same skill.

Modes (plan, fast, ultrafast; "step mode" is an alias for plan) are defined in the Modes
table in `.agents/skills/resume-tailor/SKILL.md`. Fast and ultrafast are accepted only
alongside the listing. The diagram below summarises the table; if they disagree, the
table wins.

![What each resume-tailor mode accepts, stage by stage](resume-tailor-modes.svg)

Before Step 10 assembly, the CV prose (Summary, Experience, Projects, Education and
Additional Experience) is passed through `ste80-humanizer` in Light mode when available,
preserving facts, bullet structure and the approved bold keyword set (falling back to the
built-in Banned language rules where unavailable).

Step 12, the cover letter, is optional and runs only when asked. The draft is passed
through an available humaniser skill (`ste80-humanizer` in Light mode in Antigravity,
`humanizer` in Claude Code, or the built-in Banned language rules in Codex) and shown for
approval; once approved it is saved to the track's `Cover Letters/HTML/` from
`Dexter_Fernandes_Cover_Letter_template_1.html`, or `_0` when the CV used template `_0`,
and audited.

## Exporting to PDF

After Step 11, render with `html2pdf.sh` from the repo root:

```bash
./html2pdf.sh                        # build every missing or stale PDF under */*/HTML/
./html2pdf.sh CV SLAM/Resumes        # limit the sweep to tracks or directories
./html2pdf.sh --force CV             # rebuild regardless of timestamps
./html2pdf.sh path/to/CV.html        # render one file, always
./html2pdf.sh -o ~/cv.pdf CV.html    # render one file to a chosen path
```

PDFs from `<Track>/<Section>/HTML/` land in the sibling `pdf/` directory under the same
basename. Rendering is headless Chrome (set `CHROME_BIN` to override detection), fully
offline, with Archivo loaded from `assets/fonts/`. Local static fonts matter: the variable
font Google Fonts serves cannot be embedded properly by Chrome's PDF backend, so it falls
back to Type 3 glyph drawings (about 4x the file size, weaker ATS text layer). If the
fonts are missing they are fetched automatically; `./html2pdf.sh --refresh-fonts` re-fetches
them.

Each PDF is checked after rendering, and problems are flagged with `!` on its line:
a resume that is not two pages (over 1.25 for template 2), Type 3 fonts or Archivo missing, and too little extractable
text for an ATS. Warnings do not change the exit status; a failed render does.

The script only counts pages, so still open the PDF and check for stranded headings or a
single orphaned bullet on the last page.

## Keeping the master CV current

`Dexter_Fernandes_Master_CV.md` is the only source of truth; the workflow never edits it. Add
new roles, projects, metrics and skills there by hand (or ask the agent to, explicitly), and
commit the change. Do not create per-track copies: every track reads the root file.
PLC content stays out of the master; `PLC/` tailors from transferable experience only.
