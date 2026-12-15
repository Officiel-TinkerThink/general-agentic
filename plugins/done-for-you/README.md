# done-for-you

Turns plain-language requests into finished, checked results for non-technical people.

- **Skills:** `do` (main), `report` (team job for managers), plus `write`, `research`, `decide`, `plan`, `check`, `analyze-data`, and `help`. Each preset skill carries its own settings and the full method, so it works even where other skills' files are not loaded.
- **Agents (Cowork and Claude Code):** `researcher`, `writer`, `critic`, `fact-checker`, `reviewer`. The skill running in the main session acts as the orchestrator, because sub-agents cannot start other sub-agents.
- **Plain chat:** agents are not loaded, so each skill falls back to researching and reviewing in sequence.

Models: the helper agents use `model: haiku`, which follows the newest Haiku on the Anthropic API (on Bedrock, Vertex and some other providers the alias points to an older Haiku). The orchestrating skill runs on whatever model the person has chosen. The plugin only runs inside Claude, so it has no OpenAI path.

Flow: size the job (Quick, Standard, Deep, Team report). Smaller jobs: brief, research in parallel, draft, critic and fact-checker in parallel, fix (up to 2 or 3 rounds), hand over with a short answer first.

Team reports (`skills/report/references/team-playbook.md`): no fixed sequence. The lead keeps a state file and at each point chooses one move (research, analyse, synthesise, write, review round, finish), logging why. Review rounds are set by the person: a number is a maximum, "until it's done" is unlimited with a safety cap of 10, the default is 3. The lead stops when the critic passes and the reviewer says READY, when the rounds are used, or when the job stalls.

See the repository README for install and use, and `evals/log.md` for test results.

## Install

```
claude plugin marketplace add Officiel-TinkerThink/general-agentic
claude plugin install done-for-you@everyday-ai-plugins
```
