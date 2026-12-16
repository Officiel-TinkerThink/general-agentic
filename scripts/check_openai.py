#!/usr/bin/env python3
"""Check the OpenAI version of Done For You with the real Codex CLI. No OpenAI key needed.

    python3 scripts/check_openai.py              # install from GitHub (what users get)
    python3 scripts/check_openai.py --local      # install from this folder (before pushing)

Needs the Codex CLI on PATH (npm install -g @openai/codex) or in $CODEX_BIN.
It uses a throwaway Codex home, so your own Codex setup is not touched. It checks that:
the files have no Claude-only text left; the agent files have the fields Codex needs;
Codex can add the marketplace and install the plugin; Codex shows all nine skills to the
model; and the helper model exists in Codex's model list.
"""
import json, os, re, shutil, subprocess, sys, tempfile, tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "openai" / "done-for-you"
REPO = "Officiel-TinkerThink/general-agentic"
SKILLS = ["analyze-data", "check", "decide", "do", "help", "plan", "report", "research", "write"]
CODEX = os.environ.get("CODEX_BIN") or shutil.which("codex")
fails = []

def check(ok, what):
    print(("PASS " if ok else "FAIL ") + what)
    if not ok:
        fails.append(what)

def codex(home, *args, cwd=None):
    env = dict(os.environ, CODEX_HOME=str(home))
    return subprocess.run([CODEX, *args], env=env, cwd=cwd, capture_output=True, text=True, timeout=300)

# 1. Files
manifest = json.loads((PLUGIN / "plugin.json").read_text())
version = manifest["version"]
check(manifest["name"] == "done-for-you", "plugin.json name is done-for-you")
for s in SKILLS:
    f = PLUGIN / "skills" / s / "SKILL.md"
    check(f.exists() and f.read_text().startswith(f"---\nname: {s}\n"), f"skill {s} has SKILL.md with name")
left = [str(f.relative_to(PLUGIN)) for f in PLUGIN.rglob("*.md")
        if re.search(r"\$ARGUMENTS|done-for-you:(researcher|critic|writer|reviewer|fact-checker)|Haiku|artifact", f.read_text())]
check(not left, f"no Claude-only text left {left if left else ''}")
luna = None
for t in sorted((PLUGIN / "codex-agents").glob("*.toml")):
    a = tomllib.loads(t.read_text())
    luna = a.get("model")
    check(all(a.get(k) for k in ("name", "description", "developer_instructions")), f"agent {t.name} has name, description, developer_instructions")

# 2. Real Codex
if not CODEX:
    check(False, "Codex CLI found (install with: npm install -g @openai/codex)")
else:
    home = Path(tempfile.mkdtemp(prefix="codex-check-"))
    work = home / "work"; work.mkdir()
    src = str(ROOT) if "--local" in sys.argv else REPO
    r = codex(home, "plugin", "marketplace", "add", src)
    check(r.returncode == 0, f"codex plugin marketplace add {src}")
    r = codex(home, "plugin", "add", "done-for-you@everyday-ai-plugins")
    check(r.returncode == 0, "codex plugin add done-for-you@everyday-ai-plugins")
    r = codex(home, "plugin", "list")
    check(re.search(r"done-for-you@everyday-ai-plugins\s+installed, enabled\s+" + re.escape(version), r.stdout) is not None,
          f"plugin shows as installed and enabled, version {version}")
    r = codex(home, "debug", "prompt-input", "hello", cwd=work)
    shown = set(re.findall(r"done-for-you:([a-z-]+): \(file:", r.stdout))
    check(shown == set(SKILLS), f"Codex lists all nine skills to the model ({len(shown)} shown)")
    r = codex(home, "debug", "models")
    try:
        slugs = {m.get("slug") for m in json.loads(r.stdout).get("models", [])}
    except Exception:
        slugs = set()
    check(luna in slugs, f"helper model {luna} is in Codex's model list")
    print(f"(Codex {codex(home, '--version').stdout.strip()}, throwaway home {home})")

print(f"\n{'ALL PASS' if not fails else str(len(fails)) + ' FAILED'}")
sys.exit(1 if fails else 0)
