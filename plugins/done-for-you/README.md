# done-for-you

Turns plain-language requests into finished, checked results for non-technical people.

- **Skills:** `do` (main), plus `write`, `research`, `decide`, `plan`, `check`, `analyze-data`, and `help`. Each preset skill carries its own settings and the full method, so it works even where other skills' files are not loaded.
- **Agents (Cowork and Claude Code):** `researcher`, `critic`, `fact-checker`. The skill running in the main session acts as the orchestrator, because sub-agents cannot start other sub-agents.
- **Plain chat:** agents are not loaded, so each skill falls back to researching and reviewing in sequence.

Flow: size the job (Quick, Standard, Deep), then brief, research in parallel, draft, critic and fact-checker in parallel, fix (up to 2 or 3 rounds), and finally hand over with a short answer first.

See the repository README for install and use, and `evals/log.md` for test results.

## Install

```
claude plugin marketplace add Officiel-TinkerThink/general-agentic
claude plugin install done-for-you@everyday-ai-plugins
```
