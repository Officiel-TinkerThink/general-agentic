# Research notes: why the plugin is built this way

## What non-technical people need from an AI assistant
- **The finished thing, not advice about it.** The common complaint is having to babysit a chatbot: ask, read tips, ask again, stitch pieces together. So every skill's first rule is "deliver the product", and small obvious extras (a translation for the recipients, a staff version, a question sheet) are done rather than offered.
- **Few questions.** At most 3, once, each with a default, and only when a wrong guess would waste the whole job. Otherwise the assumptions that matter are stated at the top.
- **Effort that fits the ask.** A quick question should not get a report, and a report should not be a paragraph. The plugin sizes every job as Quick, Standard or Deep, and the person can override with "quick" or "take your time".
- **Trust.** Sources on key facts, plain labels for estimates and for anything not confirmed, and a separate check before handover.
- **Safety.** It never sends, buys, books, signs or submits. Health, legal, tax and money answers say when a professional should confirm.

## What we borrowed and from where
- **Anthropic's multi-agent research system** (anthropic.com/engineering/multi-agent-research-system): a lead plans and sends parallel sub-agents, each with a detailed brief; effort scales with the question (simple fact-finding with 1 agent and 3 to 10 tool calls, comparisons with 2 to 4 sub-agents, complex research with more); search broad then narrow; prefer primary sources; judge the end result. These map directly to the Quick, Standard and Deep sizes and to the researcher brief.
- **Anthropic's knowledge-work plugins** (github.com/anthropics/knowledge-work-plugins): role plugins built from plain Markdown skills and agents, no code. Done For You follows the same structure so anyone can read and edit it.
- **Claude plugin format** (Claude Code plugin docs and plugins reference): `.claude-plugin/plugin.json`, `skills/<name>/SKILL.md`, `agents/*.md`, and a `marketplace.json` so a GitHub repo can be added as a marketplace. Checked with `claude plugin validate`.

## Platform facts that shaped the design
- **Sub-agents cannot start other sub-agents.** So the orchestrator is a skill that runs in the main session, and the researcher, critic and fact-checker are agents it sends out.
- **Plain chat on claude.ai loads skills but not agents.** So every skill has a "without sub-agents" fallback: research step by step, then review against a written quality bar as a strict fresh reader. Testing showed this fallback alone passes every test case.
- **Skills may not be able to read other skills' folders on every platform.** So each preset skill (write, research, decide, plan, check, analyze-data) carries the full method itself instead of pointing to the `do` skill's files.
- **No scripts or binaries**, so it installs on claude.ai and Cowork as well as Claude Code.

## What testing changed
Three rounds on seven realistic requests (work requests from a drug distribution business and personal requests from family), graded blind by separate reviewers. See `evals/log.md`. The biggest gains came from:
1. A short answer in chat before any long document, and word limits per job size (the first version wrote 3,000 to 4,800 words for family and boss questions).
2. The review loop: in round 1 the critic and fact-checker caught 7 wrong facts and 7 unsupported claims in two jobs.
3. Writing in the language of the people who will use the result, with a line saying so.
4. Checking that a rule is the newest version and that its wording matches the draft (the cold-chain test turned on a 2025 regulation replacing a 2019 one).
5. Acting on problems it flags (a partial month, holiday prices) instead of only mentioning them.

## Version 0.4: manager-level team jobs
The owner's feedback was that the first tests were toy jobs. The people this is for are
managers who want a real piece of work done (an impact analysis, a market entry, a vendor
choice, a board brief) and a report they can forward. Two design choices came from that:
- **A free-flowing lead, not a pipeline.** Anthropic's write-up of its multi-agent research
  system describes a lead that plans, delegates, and decides from results what to do next,
  rather than a fixed chain. The owner asked for the same: the lead chooses the next step
  each time. The playbook gives it a menu of moves and judgment rules (start from the data
  if there is data; get the official text of a rule first; research again only for the
  gaps a review names), plus a stop rule, not an order of steps.
- **The person sets the amount of reviewing.** "Review it 5 times", "until it's done" or
  nothing (3). Unlimited has a cap of 10 rounds, and the lead also stops if the same
  problems come back twice and research can't settle them, so it can't loop forever.
The writer and reviewer were added as separate roles so drafting and final checking are
done with fresh eyes, as with a human team. Results are in `evals/manager/log.md`.
