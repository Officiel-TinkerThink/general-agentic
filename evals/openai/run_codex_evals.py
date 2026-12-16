#!/usr/bin/env python3
"""Run the five manager test jobs on the OpenAI version, inside the real Codex CLI.

This needs your own OpenAI access, so run it on your computer:
    npm install -g @openai/codex
    codex login                      # or set CODEX_API_KEY
    python3 evals/openai/run_codex_evals.py            # all five jobs
    python3 evals/openai/run_codex_evals.py M2 M4      # some of them

Each job runs in a throwaway Codex home (your own Codex setup is not touched) with the
plugin installed from GitHub, the five helper agents installed, live web search on, and
write access only to the job's own folder. Results go to evals/openai/round-<date>/<job>/:
the report files Codex saved, handover.md (its last chat message) and events.jsonl (the
full run, to see which helpers it spawned and on which model).
Then grade each final report with evals/manager/GRADE-PROMPT.md and add the scores to
evals/openai/log.md.
"""
import datetime, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CASES = (ROOT / "evals" / "manager" / "cases.md").read_text()
FIXTURES = ROOT / "evals" / "manager" / "fixtures"
AGENTS = ROOT / "openai" / "done-for-you" / "codex-agents"
SOURCE = os.environ.get("DFY_SOURCE", "Officiel-TinkerThink/general-agentic")  # or a local path
CODEX = os.environ.get("CODEX_BIN") or shutil.which("codex") or sys.exit("Install the Codex CLI first: npm install -g @openai/codex")

def jobs():
    for m in re.finditer(r"^## (M\d)\. .*?\n(.*?)(?=^## M\d|\Z)", CASES, re.S | re.M):
        body = m.group(2)
        req = re.search(r'Request: "(.*?)"', body, re.S)
        att = re.search(r"Attached: `fixtures/([^`]+)`", body)
        yield m.group(1), " ".join(req.group(1).split()), att.group(1) if att else None

def run(job, request, attach, out):
    home = Path(tempfile.mkdtemp(prefix=".dfy-codex-", dir=Path.home()))  # Codex refuses a home under /tmp
    work = out / "job"
    work.mkdir(parents=True)
    env = dict(os.environ, CODEX_HOME=str(home))
    # keep the sign-in from your normal Codex home
    for f in ("auth.json",):
        p = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")) / f
        if p.exists():
            shutil.copy(p, home / f)
    (home / "config.toml").write_text('web_search = "live"\n')
    for args in (["plugin", "marketplace", "add", SOURCE], ["plugin", "add", "done-for-you@everyday-ai-plugins"]):
        subprocess.run([CODEX, *args], env=env, check=True)
    shutil.copytree(AGENTS, home / "agents")
    if attach:
        shutil.copy(FIXTURES / attach, work / attach)
        request += f" (Attached file: {attach} in this folder.)"
    prompt = ("Use the done-for-you:report skill for this request. Today is "
              f"{datetime.date.today():%d %B %Y}. I am a manager and will not answer questions.\n\n{request}")
    with open(out / "events.jsonl", "w") as ev:
        r = subprocess.run([CODEX, "exec", "--json", "--skip-git-repo-check", "--sandbox", "workspace-write",
                            "-C", str(work), "-o", str(out / "handover.md"), prompt],
                           env=env, stdin=subprocess.DEVNULL, stdout=ev, stderr=subprocess.STDOUT)
    shutil.rmtree(home, ignore_errors=True)
    print(f"{job}: exit {r.returncode}, files in {work}")

def main():
    want = set(sys.argv[1:])
    base = ROOT / "evals" / "openai" / f"round-{datetime.date.today():%Y-%m-%d}"
    for job, request, attach in jobs():
        if want and job not in want:
            continue
        out = base / job
        if out.exists():
            print(f"{job}: {out} already exists, skipped")
            continue
        run(job, request, attach, out)

if __name__ == "__main__":
    main()
