# OpenAI version: test log

## 16 Dec 2026 (v0.4.3), real Codex CLI 0.178, no OpenAI sign-in

What was run, and the result:
- `codex plugin marketplace add Officiel-TinkerThink/general-agentic` and
  `codex plugin add done-for-you@everyday-ai-plugins`: both work; the plugin shows as
  installed and enabled. (v0.4.2 from GitHub, then v0.4.3 from the local folder.)
- `codex debug prompt-input`: Codex lists all nine skills to the model as
  `done-for-you:<name>`. By default Codex 0.178 hides skill descriptions
  (`omit_skill_descriptions` is on), so the model picks a skill by its name alone. The
  README now tells people to type `$report` (Codex) or `@` (ChatGPT) to be sure.
- `codex debug models`: `gpt-6-luna` is in the list and is the newest Luna
  (GPT-5.6-Luna is marked legacy and points to it). It supports the `medium` effort the
  helpers use. The pinned model name is right.
- Helper agent files (`codex-agents/*.toml`) have the fields Codex's subagent docs
  require (name, description, developer_instructions) plus model and effort.
- Instruction walk-through of `report` as a Codex lead would read it (done by a Claude
  agent, not GPT). It found one line left over from the Claude version (the request
  placeholder `$ARGUMENTS` in `report`), unclear helper file paths, "review it 5 times"
  readable as exactly 5, a handover example that did not add up, and ChatGPT self-review
  counting rounds without fixes. All fixed in v0.4.3 (source and build script); the build
  now stops if any Claude-only text is left.

Not run: any job on a GPT model. Running needs an OpenAI sign-in, and this test machine
cannot reach api.openai.com or chatgpt.com. The runner `evals/openai/run_codex_evals.py`
was checked up to the point where Codex asks for the sign-in.

## To do on a machine signed in to Codex
1. `python3 scripts/check_openai.py` (should print ALL PASS).
2. `python3 evals/openai/run_codex_evals.py` (about 20 to 40 minutes per job).
3. Grade each `final report` with `evals/manager/GRADE-PROMPT.md`; add the scores here,
   next to the Claude scores (round 1: 28 to 33 out of 35; round 2: 30 to 33).
4. In `events.jsonl`, check that helpers were spawned as separate agents on gpt-6-luna.
