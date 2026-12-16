#!/usr/bin/env python3
"""Build the OpenAI (Codex / ChatGPT) version of Done For You from the Claude version.

The Claude plugin in plugins/done-for-you is the source of truth. Run this after any
change to it:  python3 scripts/build_openai.py
To move the helpers to a newer Luna model, change LUNA_MODEL and run it again.
"""
import json, re, shutil, zipfile
from pathlib import Path

LUNA_MODEL = "gpt-6-luna"          # OpenAI's newest efficient model as of Dec 2026
LUNA_EFFORT = "medium"
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "plugins" / "done-for-you"
OUT = ROOT / "openai" / "done-for-you"

claude_manifest = json.loads((SRC / ".claude-plugin" / "plugin.json").read_text())
VERSION = claude_manifest["version"]

HELPERS = {  # Claude agent file -> OpenAI helper name
    "researcher": "done_for_you_researcher",
    "critic": "done_for_you_critic",
    "fact-checker": "done_for_you_fact_checker",
    "writer": "done_for_you_writer",
    "reviewer": "done_for_you_reviewer",
}

HELPER_SECTION = f"""
## Helpers on OpenAI (Codex and ChatGPT)

This plugin has five helpers: the researcher, the writer, the critic, the fact-checker and the reviewer. Their full instructions are in the plugin's `helpers/` folder, two folders up from this SKILL.md: `../../helpers/researcher.md`, `../../helpers/writer.md`, `../../helpers/critic.md`, `../../helpers/fact-checker.md` and `../../helpers/reviewer.md`. Use only the helpers named in this skill's steps above.

- **If custom agents with these names exist** (`{HELPERS['researcher']}`, `{HELPERS['writer']}`, `{HELPERS['critic']}`, `{HELPERS['fact-checker']}`, `{HELPERS['reviewer']}`) (Codex, after the optional agent files are installed), spawn those by name. They are set to the `{LUNA_MODEL}` model.
- **Otherwise, if you can spawn subagents** (Codex), spawn a subagent for each helper with model `{LUNA_MODEL}` and reasoning effort `{LUNA_EFFORT}`, and give it the matching helper file's instructions plus its task.
- Run independent helpers in parallel: spawn them all first, then wait for all of them. Spawn the researchers together, and the two checkers this skill names (the critic with the fact-checker, or the critic with the reviewer) together.
- Give each helper full (absolute) paths to any folder or file it needs. Helpers search and open web pages with the web search tool.
- **If you cannot spawn subagents** (for example in a ChatGPT chat), do each helper's job yourself, one after another, following its instructions as closely as you can.
- **If `{LUNA_MODEL}` is not available**, use the smallest fast model you are offered and say nothing about it to the person.

If the helper files cannot be opened, here is what each helper does:
- **Researcher:** answers one sub-question. Search broad, then narrow; open primary and official sources; check dates; cross-check key facts; 5 to 15 searches. Returns: answer in brief, findings with source and date and confidence, conflicts, gaps, best sources.
- **Critic:** reads the draft as the person who asked. Checks it delivers the actual thing, covers every part and the common case, states key assumptions, acts on problems it flags, stays within length, reads easily, and does small extras instead of offering them. Returns PASS or REVISE with must-fix and should-fix lists, the likely follow-up question, and research still needed.
- **Writer:** writes or revises the report in the work folder from the brief, state, analysis and research notes, only from that evidence, recommendation first, numbers consistent, `[GAP: ...]` where evidence is missing; revises only the sections named and saves the next draft version. Returns the file, sections changed and gaps, under 120 words.
- **Reviewer:** the last check on a team report. Checks up to about 15 key claims against sources, redoes the sums, checks numbers match across the report and the summary matches the body, and judges whether it can be forwarded with no edits. Saves `reviews/reviewer-rN.md`; returns READY or NOT READY with must-fix items.
- **Fact-checker:** checks up to about 20 claims the person will act on against their sources, compares rule paraphrases with the rule's own words, checks the rule is the newest version, and redoes every calculation. Returns wrong, unsupported and confirmed claims with corrections.

If a rule's wording is found only on an unofficial site, use it, name the site, and mark the wording as not confirmed against the official text.
"""

def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    fm, body = m.group(1), text[m.end():]
    fields = {}
    for line in fm.splitlines():
        if re.match(r"^[a-z_-]+:", line):
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip()
    return fields, body

def convert_body(body):
    # Codex and ChatGPT have no $ARGUMENTS: the request is the latest message.
    body = re.sub(r"^The request is: \$ARGUMENTS\n\nIf that line is empty, the request is the person's latest message\.",
                  "The request is the person's latest message, plus anything they pasted or attached.", body, flags=re.M)
    body = re.sub(r"^The request is: \$ARGUMENTS\n\nIf that line is empty, the request is the person's latest message(.*?)\.\n",
                  lambda m: "The request is the person's latest message" + " ".join(m.group(1).split()) + ".\n",
                  body, flags=re.M | re.S)
    body = re.sub(r"^(\w[\w ]*): \$ARGUMENTS\n\(If empty, use (.*?)\)",
                  lambda m: f"{m.group(1)}: {m.group(2)[0].upper() + m.group(2)[1:]}", body, flags=re.M)
    reps = [
        ("Send independent helpers in parallel in one message.", "Spawn independent helpers together, then wait for all of them."),
        ("in parallel in one message", "in parallel (spawn them all, then wait)"),
        ("Use the `done-for-you:researcher` agent.", "Use the researcher helper (see \"Helpers on OpenAI\" below)."),
        ("`done-for-you:researcher` agents", "researcher helpers"),
        ("`done-for-you:researcher`", "the researcher helper"),
        ("`done-for-you:critic`", "the critic helper"),
        ("`done-for-you:fact-checker`", "the fact-checker helper"),
        ("`done-for-you:writer`", "the writer helper"),
        ("`done-for-you:reviewer`", "the reviewer helper"),
        ("If you cannot start helpers (for example in plain chat)", "If you cannot spawn subagents (for example in a ChatGPT chat)"),
        ("In plain chat, put it in\n  an artifact if available", "In a ChatGPT chat, put it in\n  a canvas if available"),
        ("Without files (plain chat)", "Without files (a ChatGPT chat)"),
        ("a Word file if a Word/docx skill is available", "a Word file if you can make one without installing anything"),
        ("a Word file if a docx skill is available", "a Word file if you can make one without installing anything"),
        ("Word file if a docx skill is available", "Word file if you can make one without installing anything"),
        ("The helper agents are set to run on the latest Haiku model; start them as defined and do not pass a different model.",
         f"The helpers run on the `{LUNA_MODEL}` model."),
        ("(they run on the latest Haiku; do not pass another model)", f"(on the `{LUNA_MODEL}` model)"),
        ("If the sub-agent tool is not available (for example in a plain chat)", "If you cannot spawn subagents (for example in a ChatGPT chat)"),
        ("If the sub-agent tool is not available", "If you cannot spawn subagents"),
        ("Without sub-agents", "Without subagents"),
        ("(Cowork, Claude Code)", "(Codex, or ChatGPT with file tools)"),
        ("In a plain chat, put a long document", "In a ChatGPT chat, put a long document"),
        ("in an artifact if available", "in a canvas if available"),
        ("long documents go in an artifact if available", "long documents go in a canvas if available"),
        ("asks Claude to", "asks the assistant to"),
        ("No sub-agents, no files", "No subagents, no files"),
        ("These rules follow how Anthropic's own research system scales work", "These rules follow published practice for multi-agent research"),
    ]
    for a, b in reps:
        body = body.replace(a, b)
    return body

def build_skill(src_dir, dst_dir):
    dst_dir.mkdir(parents=True, exist_ok=True)
    fields, body = frontmatter((src_dir / "SKILL.md").read_text())
    desc = fields["description"]
    if fields.get("when_to_use"):
        desc = f"{desc} {fields['when_to_use']}"
    desc = convert_body(desc).replace("asks Claude to", "asks the assistant to")
    if len(desc) > 1024:
        desc = desc[:1020].rsplit(" ", 1)[0] + "..."
    body = convert_body(body)
    if "helper" in body:
        body = body.rstrip() + "\n" + HELPER_SECTION
    (dst_dir / "SKILL.md").write_text(f"---\nname: {fields['name']}\ndescription: {json.dumps(desc)}\n---\n{body}")
    for ref in (src_dir / "references").glob("*.md") if (src_dir / "references").exists() else []:
        (dst_dir / "references").mkdir(exist_ok=True)
        (dst_dir / "references" / ref.name).write_text(convert_body(ref.read_text()).replace("No sub-agents.", "No subagents."))

HELP = """---
name: help
description: "Explains in plain words what the Done For You plugin can do, with ready-to-copy example requests. Use only when someone asks what this plugin does, how to use it, or what they can ask for."
---

# Done For You: what I can do

Reply to the person in their language with the text below, adjusted lightly to sound natural. Keep it short and friendly. Do not add anything about how it works inside.

---

**Just tell me what you need, in normal words. I'll do the work, check it, and give you the finished result.** You don't need to guide me step by step.

You can simply ask. To pick a kind of job yourself, name it: in Codex type `$` and the name (for example `$report`); in ChatGPT type `@` and pick Done For You.

| Name | What you get | Try asking |
|---|---|---|
| `report` | A finished report for your boss or board: researched, written and checked by a team | "What does the new BPOM distribution rule mean for our 12 branches? Report for the CEO." |
| `do` | Anything: the finished result | "Turn these meeting notes into an action list with names and dates" |
| `research` | A short report with sources and what it means for you | "Research the new rules for selling vitamins online in Indonesia" |
| `write` | An email, letter, memo or proposal, ready to send | "Write a polite reply to this customer complaint" (paste it) |
| `decide` | A recommendation with a comparison table | "Which of these 3 delivery companies should we use?" |
| `plan` | A full plan with timeline, checklist and costs | "Plan a 3-day team outing to Bandung for 25 people" |
| `check` | Problems found and a fixed version | "Check this contract before I sign" (attach it) |
| `analyze-data` | Plain-language answers from your spreadsheet | "Which products sold less this month?" (attach the file) |

**How much effort:** I size the work to your request. Add **"quick"** for a fast answer or **"take your time"** / **"deep"** for a thorough job.

**How much checking (reports):** a report is reviewed up to 3 times by default (it stops once it passes). Say **"review it 5 times"** or **"keep reviewing until it's done"** to change that.

**What I won't do on my own:** send emails, buy, book, sign or submit anything. I prepare it, you press the button.
"""

def helper_text(name):
    fields, body = frontmatter((SRC / "agents" / f"{name}.md").read_text())
    return fields["description"], body.strip()

def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "skills").mkdir(parents=True)
    for skill in sorted((SRC / "skills").iterdir()):
        if skill.name == "help":
            (OUT / "skills" / "help").mkdir()
            (OUT / "skills" / "help" / "SKILL.md").write_text(HELP)
        else:
            build_skill(skill, OUT / "skills" / skill.name)
    leftovers = [str(f.relative_to(OUT)) for f in OUT.rglob("*.md")
                 if re.search(r"\$ARGUMENTS|done-for-you:(researcher|critic|writer|reviewer|fact-checker)|Haiku", f.read_text())]
    if leftovers:
        raise SystemExit(f"Claude-only text left in: {leftovers}")
    (OUT / "helpers").mkdir()
    (OUT / "codex-agents").mkdir()
    for name, oname in HELPERS.items():
        desc, body = helper_text(name)
        (OUT / "helpers" / f"{name}.md").write_text(f"# {name.replace('-', ' ').title()}\n\n{desc}\n\n{body}\n")
        toml = (f'name = "{oname}"\n'
                f'description = {json.dumps(desc)}\n'
                f'model = "{LUNA_MODEL}"\n'
                f'model_reasoning_effort = "{LUNA_EFFORT}"\n'
                f'developer_instructions = """\n{body}\n"""\n')
        (OUT / "codex-agents" / f"{oname}.toml").write_text(toml)
    manifest = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "name": "done-for-you",
        "version": VERSION,
        "description": claude_manifest["description"],
        "author": claude_manifest.get("author"),
        "repository": "https://github.com/Officiel-TinkerThink/general-agentic",
        "keywords": claude_manifest.get("keywords", []),
        "extensions": {"com.openai": {"interface": {
            "displayName": "Done For You",
            "shortDescription": "Ask in plain words, get the finished result, already checked.",
            "longDescription": "For people who are not technical. Sizes the job, researches with sources, runs bigger reports as a team (researchers, writer, critic, reviewer) led by an orchestrator that picks each next step, fixes what the reviews find, and hands over the finished result with a short answer first. Never sends, buys or submits anything for you.",
            "developerName": "Officiel-TinkerThink",
            "category": "Productivity",
            "defaultPrompt": "Use Done For You to "}}},
    }
    manifest = {k: v for k, v in manifest.items() if v is not None}
    (OUT / "plugin.json").write_text(json.dumps(manifest, indent=2) + "\n")
    (OUT / "README.md").write_text(
        "# done-for-you (OpenAI version)\n\n"
        "Built from the Claude version in `plugins/done-for-you` by `scripts/build_openai.py`. Do not edit these files by hand; edit the Claude version and rebuild.\n\n"
        f"- Skills: the same nine as the Claude version, including `report`, the team job.\n- Helpers: researcher, writer, critic, fact-checker and reviewer, run on `{LUNA_MODEL}`.\n"
        "- `codex-agents/`: optional Codex custom agent files. OpenAI plugins cannot ship agents yet, so copy these into `~/.codex/agents/` to give the helpers fixed names. Without them, the skills spawn helpers with the same model and instructions.\n\n"
        "Install in Codex:\n\n```\ncodex plugin marketplace add Officiel-TinkerThink/general-agentic\ncodex plugin add done-for-you@everyday-ai-plugins\n```\n\n"
        "Check it (no OpenAI key needed): `python3 scripts/check_openai.py`. Run the manager test jobs on GPT (needs `codex login`): `python3 evals/openai/run_codex_evals.py`.\n")
    mk = ROOT / ".agents" / "plugins"
    mk.mkdir(parents=True, exist_ok=True)
    (mk / "marketplace.json").write_text(json.dumps({
        "name": "everyday-ai-plugins",
        "interface": {"displayName": "Everyday AI Plugins"},
        "plugins": [{
            "name": "done-for-you",
            "source": {"source": "local", "path": "./openai/done-for-you"},
            "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
            "category": "Productivity"}]}, indent=2) + "\n")
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    with zipfile.ZipFile(dist / "done-for-you-openai.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(OUT.rglob("*")):
            if f.is_file():
                z.write(f, Path("done-for-you") / f.relative_to(OUT))
    print("built", OUT, "version", VERSION, "helpers on", LUNA_MODEL)

if __name__ == "__main__":
    main()
