#!/usr/bin/env python3
"""Antigravity and Claude Code hooks for the resume-tailor skill.

pre:   template edits are denied during tailoring (asked outside tailoring in AGY).
       Master CV edits need the user's approval, and are denied once the workflow has
       reached Step 5 (strategy approved). The cv-html-builder subagent may only be
       dispatched once a saved reply shows Step 4.
post:  after a write to */Resumes/HTML/*.html or */Cover Letters/HTML/*.html, run the
       Step 11 (CV) or Step 12 (cover letter) mechanical checks.
audit: the same checks on a named file, for use outside a hook (including Codex).
"""
import html, json, re, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MASTER = ROOT / "Dexter_Fernandes_Master_CV.md"
TEMPLATES = set(ROOT.glob("Dexter_Fernandes_*_template_*.html"))
BUILDER = "cv-html-builder"
PLACEHOLDERS = ["Full Name", "Target Job Title", "Company Name", "Job Title", "JOB TITLE",
                "YYYY", "Category", "Comma-separated", "example.com", 'href="#"',
                "username", "Project Name", "Dissertation: Title", "University Name"]
LETTER_PLACEHOLDERS = ["Company Name", "Job Title", "Parent Company", "City, Region",
                       "DD Month YYYY", "Salutation", "Paragraph text"]
# Two-page word budgets. Template _1 (EB Garamond, 11pt) holds ~100 fewer words than _0.
# Template _2 runs 1 to 1.25 pages, marked by its cv-pages meta.
TARGETS = {"cv": "900 to 1,050", "cv1": "800 to 950", "cv2": "470 to 640", "letter": "250 to 450"}
SHORT = 'name="cv-pages" content="1.25"'


def is_agy(event):
    """True when stdin payload uses Antigravity's camelCase hook schema."""
    return "toolCall" in event or "hookEventName" in event or "transcriptPath" in event


def extract(event):
    """Return (agy, resolved_path_or_None, subagent_name, transcript_path)."""
    if is_agy(event):
        tc = event.get("toolCall")
        args = tc.get("args", {}) if isinstance(tc, dict) and isinstance(tc.get("args"), dict) else {}
        raw = (args.get("Path") or args.get("TargetFile")
               or args.get("file_path") or args.get("path") or "")
        cwd = event.get("cwd") or ""
        if raw:
            path = (Path(cwd) / raw).resolve() if cwd else Path(raw).resolve()
        else:
            path = None
        subagent = args.get("TypeName") or ""
        return True, path, subagent, event.get("transcriptPath", "")
    tool_input = event.get("tool_input", {})
    raw = tool_input.get("file_path", "")
    path = Path(raw).resolve() if raw else None
    return False, path, tool_input.get("subagent_type", ""), event.get("transcript_path", "")


def target(kind, text):
    if kind == "cv" and SHORT in text:
        return TARGETS["cv2"]
    return TARGETS["cv1" if kind == "cv" and "EB+Garamond" in text else kind]


def last_step(transcript):
    """Latest `Step N/12` label in the model's own replies (AGY or Claude Code); 0 if none."""
    step = 0
    if not transcript:
        return step
    p = Path(transcript)
    if p.name == "transcript.jsonl":
        full = p.with_name("transcript_full.jsonl")
        if full.is_file():
            p = full
    try:
        lines = p.open(encoding="utf-8")
    except OSError:
        return step
    with lines:
        for line in lines:
            try:
                obj = json.loads(line)
            except ValueError:
                continue
            texts = []
            if obj.get("type") == "PLANNER_RESPONSE" and isinstance(obj.get("content"), str):
                texts.append(obj["content"])
            elif obj.get("type") == "assistant":
                content = obj.get("message", {}).get("content", [])
                for block in content if isinstance(content, list) else []:
                    if isinstance(block, dict) and block.get("type") == "text":
                        texts.append(block.get("text", ""))
            for text in texts:
                for n in re.findall(r"^Step (\d+)/12", text, re.M):
                    step = int(n)
    return step


def pre(event):
    agy, path, subagent, transcript = extract(event)
    if subagent == BUILDER:
        # Step 4, not 5: the transcript holds only finished messages, and fast and
        # ultrafast mode print Step 5 in the same message that dispatches the builder.
        if last_step(transcript) >= 4:
            return {} if agy else None
        decision, reason = "deny", (f"{BUILDER} is dispatched only by the resume-tailor "
                                    "skill, after Step 4. The hook reads saved messages "
                                    "only: if Step 4 is in this reply, run the Step 10 "
                                    "filename check first, then dispatch again.")
    elif path in TEMPLATES:
        if agy and last_step(transcript) == 0:
            decision, reason = "ask", ("Templates are fixed during tailoring. "
                                       "Edit this template anyway?")
        else:
            decision, reason = "deny", ("Templates are fixed. Populate a copy in the "
                                        "track's HTML/ directory.")
    elif path == MASTER:
        if last_step(transcript) >= 5:
            decision, reason = "deny", ("Strategy approved: the master CV is frozen. Keep the "
                                        "fact as an in-session factual addition.")
        else:
            decision, reason = "ask", "Add a user-supplied fact to the master CV?"
    else:
        return {} if agy else None
    if agy:
        return {"decision": decision, "reason": reason}
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                   "permissionDecision": decision,
                                   "permissionDecisionReason": reason}}


def kind_of(path):
    """'cv', 'letter' or None, from <Track>/<Resumes|Cover Letters>/HTML/*.html."""
    path = Path(path)
    if path.suffix != ".html" or path.parent.name != "HTML":
        return None
    return {"Resumes": "cv", "Cover Letters": "letter"}.get(path.parent.parent.name)


def audit(text, kind="cv"):
    """Step 11 / Step 12 mechanical checks. Returns (problems, word count)."""
    problems = []
    if "—" in text:
        problems.append(f"{text.count(chr(0x2014))} em dash(es)")
    placeholders = PLACEHOLDERS if kind == "cv" else LETTER_PLACEHOLDERS
    problems += [f"placeholder {p!r}" for p in placeholders if p in text]
    if kind == "letter":
        if re.search(r"<(ol|ul|li)\b", text):
            problems.append("list markup; the letter must be plain paragraphs")
        if re.search(r"<p[^>]*>\s*(\d+[.)]|\(\d+\))", text):
            problems.append("numbered paragraph")
    # ponytail: counts opens vs closes per tag, not nesting order; a real parser if misnesting slips through
    markup = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    for tag in ("div", "p", "ul", "li", "span", "a", "strong"):
        if len(re.findall(rf"<{tag}\b", markup)) != markup.count(f"</{tag}>"):
            problems.append(f"unbalanced <{tag}> tags")
    body = re.sub(r"<(script|style).*?</\1>", "", text, flags=re.S)
    words = len(html.unescape(re.sub(r"<[^>]+>", " ", body)).split())
    return problems, words


def post(event):
    agy, path, _, _ = extract(event)
    if agy and event.get("error"):
        return {}
    kind = kind_of(path) if path else None
    if not kind:
        return {} if agy else None
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return {} if agy else None
    problems, words = audit(text, kind)
    label = "CV" if kind == "cv" else "Cover letter"
    note = f"{label} word count: {words} (target {target(kind, text)})."
    if agy:
        if problems:
            return {"overwriteResult": (f"{path.name}: " + "; ".join(problems)
                                        + f". {note} Fix before reporting DONE.")}
        return {"overwriteResult": f"{path.name}: audit ok. {note}"}
    out = {"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": note}}
    if problems:
        out["decision"] = "block"
        out["reason"] = f"{path.name}: " + "; ".join(problems) + ". Fix before reporting DONE."
    return out


def selftest():
    # --- Claude Code format tests ---
    with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False) as t:
        for step in (4, 5):
            t.write(json.dumps({"type": "assistant", "message": {"content": [
                {"type": "text", "text": f"Step {step}/12 -- x"}]}}) + "\n")
        t.write(json.dumps({"type": "user", "message": {"content": "Step 1/12 -- Setup"}}) + "\n")
    ev = lambda p: {"tool_input": {"file_path": str(p)}, "transcript_path": t.name}
    assert last_step(t.name) == 5
    assert pre(ev(MASTER))["hookSpecificOutput"]["permissionDecision"] == "deny"
    assert pre({**ev(MASTER), "transcript_path": "/nonexistent"})["hookSpecificOutput"]["permissionDecision"] == "ask"
    assert len(TEMPLATES) >= 4, TEMPLATES
    for tpl in TEMPLATES:
        assert pre(ev(tpl))["hookSpecificOutput"]["permissionDecision"] == "deny"
        assert audit(tpl.read_text(encoding="utf-8"))[0], f"{tpl.name}: placeholders not caught"
    assert target("cv", (ROOT / "Dexter_Fernandes_Resume_template_1.html").read_text()) == TARGETS["cv1"]
    assert target("cv", (ROOT / "Dexter_Fernandes_Resume_template_0.html").read_text()) == TARGETS["cv"]
    assert target("cv", (ROOT / "Dexter_Fernandes_Resume_template_2.html").read_text()) == TARGETS["cv2"]
    assert pre(ev(ROOT / "JDs" / "x.md")) is None
    agent = {"tool_input": {"subagent_type": BUILDER}, "transcript_path": t.name}
    assert pre(agent) is None
    assert pre({**agent, "transcript_path": "/nonexistent"})["hookSpecificOutput"]["permissionDecision"] == "deny"
    assert pre({"tool_input": {"subagent_type": "Explore"}, "transcript_path": "/nonexistent"}) is None
    with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False) as t4:
        t4.write(json.dumps({"type": "assistant", "message": {"content": [
            {"type": "text", "text": "Step 4/12 -- x"}]}}) + "\n")
    assert pre({**agent, "transcript_path": t4.name}) is None
    assert pre({**ev(MASTER), "transcript_path": t4.name})["hookSpecificOutput"]["permissionDecision"] == "ask"

    # --- Antigravity format tests ---
    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        agy_t = td_path / "transcript.jsonl"
        agy_t.write_text(
            json.dumps({"type": "USER_INPUT", "content": "Step 10/12 -- spoof"}) + "\n"
            + json.dumps({"type": "GENERIC", "content": "Step 11/12 -- tool output"}) + "\n"
            + json.dumps({"type": "PLANNER_RESPONSE", "content": "Step 4/12 -- Strategy"}) + "\n",
            encoding="utf-8",
        )
        assert last_step(str(agy_t)) == 4
        agy_ev = lambda args, tp=str(agy_t): {
            "hookEventName": "PreToolUse",
            "toolCall": {"id": "t1", "name": "write_file", "args": args},
            "transcriptPath": tp,
            "cwd": str(ROOT),
        }
        assert pre(agy_ev({"Path": "Dexter_Fernandes_Master_CV.md"}))["decision"] == "ask"
        assert pre(agy_ev({"TargetFile": str(ROOT / "Dexter_Fernandes_Resume_template_1.html")}))["decision"] == "deny"
        assert pre(agy_ev({"Path": "Dexter_Fernandes_Resume_template_1.html"}, "/nonexistent"))["decision"] == "ask"
        assert pre(agy_ev({"TypeName": BUILDER})) == {}
        assert pre(agy_ev({"TypeName": BUILDER}, "/nonexistent"))["decision"] == "deny"
        assert pre(agy_ev({"TypeName": "research"}, "/nonexistent")) == {}
        assert pre(agy_ev({"Path": "JDs/x.md"})) == {}
        # transcript_full.jsonl is preferred when present alongside transcript.jsonl
        (td_path / "transcript_full.jsonl").write_text(
            json.dumps({"type": "PLANNER_RESPONSE", "content": "Step 5/12 -- Summary"}) + "\n",
            encoding="utf-8",
        )
        assert last_step(str(agy_t)) == 5
        assert pre(agy_ev({"Path": str(MASTER)}))["decision"] == "deny"
        # PostToolUse in AGY
        cv_file = td_path / "CV" / "Resumes" / "HTML" / "test.html"
        cv_file.parent.mkdir(parents=True)
        cv_file.write_text("<p>Hello world</p>", encoding="utf-8")
        post_ev = lambda p, err="": {
            "hookEventName": "PostToolUse",
            "toolCall": {"id": "t2", "name": "write_file", "args": {"Path": str(p)}},
            "error": err,
        }
        assert "audit ok" in post(post_ev(cv_file))["overwriteResult"]
        assert post(post_ev(cv_file, err="disk full")) == {}
        assert post(post_ev(td_path / "other.md")) == {}
        cv_file.write_text("<p>Full Name — broken", encoding="utf-8")
        assert "Fix before reporting DONE" in post(post_ev(cv_file))["overwriteResult"]

    # --- Mechanical audit tests ---
    assert audit("<p>a <strong>b</strong> c</p>") == ([], 3)
    problems, _ = audit("<p>Full Name — <strong>x</p>")
    assert len(problems) == 3, problems
    assert audit('<div class="page"><div class="page"><p>x</p></div>') == (["unbalanced <div> tags"], 1)
    assert audit("<!-- One <p> per paragraph --><p>x</p>")[0] == []
    assert kind_of("/r/CV/Cover Letters/HTML/x.html") == "letter"
    assert kind_of("/r/CV/Resumes/HTML/x.html") == "cv"
    assert kind_of("/r/JDs/x.md") is None
    assert audit("<p>Dear Ms Smith,</p><p>Text here.</p>", "letter") == ([], 5)
    problems, _ = audit("<p>1. First</p><ol><li>x</li></ol><p>Paragraph text</p>", "letter")
    assert len(problems) == 3, problems
    print("guard.py selftest ok")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "selftest":
        selftest()
    elif mode == "audit" and len(sys.argv) == 3:
        kind = kind_of(Path(sys.argv[2]).resolve()) or "cv"
        text = Path(sys.argv[2]).read_text(encoding="utf-8")
        problems, words = audit(text, kind)
        print("\n".join(problems + [f"words: {words} (target {target(kind, text)})"]))
        sys.exit(1 if problems else 0)
    elif mode in ("pre", "post"):
        result = (pre if mode == "pre" else post)(json.load(sys.stdin))
        if result is not None:
            print(json.dumps(result))
    else:
        sys.exit("usage: guard.py pre|post|selftest|audit FILE")
