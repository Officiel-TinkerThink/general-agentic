# done-for-you (OpenAI version)

Built from the Claude version in `plugins/done-for-you` by `scripts/build_openai.py`. Do not edit these files by hand; edit the Claude version and rebuild.

- Skills: the same nine as the Claude version, including `report`, the team job.
- Helpers: researcher, writer, critic, fact-checker and reviewer, run on `gpt-6-luna`.
- `codex-agents/`: optional Codex custom agent files. OpenAI plugins cannot ship agents yet, so copy these into `~/.codex/agents/` to give the helpers fixed names. Without them, the skills spawn helpers with the same model and instructions.

Install in Codex:

```
codex plugin marketplace add Officiel-TinkerThink/general-agentic
codex plugin add done-for-you@everyday-ai-plugins
```

Check it (no OpenAI key needed): `python3 scripts/check_openai.py`. Run the manager test jobs on GPT (needs `codex login`): `python3 evals/openai/run_codex_evals.py`.
