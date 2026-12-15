# Test log

Scores use `rubric.md` (6 criteria, 1 to 5 each, 30 points; pass = 24+ with nothing below 3). Graders were separate AI reviewers who did not see how each reply was made; in round 2 they compared old and new replies side by side without knowing which was which (key in `round-2/blind-key.json`). Graders also spot-checked facts on the web.

Note on scoring noise: the same round-1 S1 reply scored 24 from one grader and 20 from another, so differences of 1 or 2 points are within noise.

## Round 1: version 0.1

| Case | Mode | Score | Pass |
|---|---|---|---|
| Q1 PBF vs apotek | chat | 25 | yes (one outdated fact on apotek ownership) |
| Q2 WhatsApp to landlord | chat | 28 | yes |
| S1 Parents' health insurance, before review | full | 21 | no |
| S1 after critic + fact-checker | full | 24 | yes |
| S2 Cold-chain memo | chat | 25 | yes |
| S3 Sales slipping | chat | 28 | yes |
| D1 Online medicine rules, before review | full | 23 | no |
| D1 after critic + fact-checker | full | 25 | yes |
| D2 Yogyakarta trip | chat | 25 | yes (an arithmetic slip, thin budget margin) |

Main finding: the review loop works. In the two full runs the critic and fact-checker caught 7 wrong facts and 7 unsupported claims that a single pass would have handed over, and turned two failing drafts into passing ones.

Main weaknesses: replies too long for non-technical readers (S1 3,300 words, D1 4,800); no short answer in chat; small useful extras offered instead of done; acronyms undefined; key assumptions not stated; documents for staff written in the requester's language; rule versions and paraphrases not checked closely; single-figure budgets with no buffer.

## Changes in version 0.2
- Short answer in chat first for Standard and Deep jobs; Quick replies have no handover sections.
- Word limits per size.
- "Do the obvious extra, don't offer it."
- State the 2 or 3 assumptions that change the answer.
- Cover the most common real-world case.
- Write in the language of the people who will use it; add a translation for the asker.
- When a request clashes with a rule: warning first, compliant version ready to use.
- Rules: newest version, flag trial or temporary rules, quote key wording. Fact-checker compares paraphrase with source wording and redoes every calculation.
- Estimates labelled; budgets get about 10% buffer.
- New shapes: instruction memo, compliance checklist; decisions get catches and next steps.
- Preset skills made self-contained (they no longer point into another skill's folder, which may not load on claude.ai).
- analyze-data: checks for partial periods, units versus money, missing prices; suggested actions.

## Round 2: version 0.2, all in plain-chat mode (no sub-agents)

| Case | v0.1 | v0.2 | Better |
|---|---|---|---|
| Q1 | 27 | 29 | v0.2 |
| S2 | 28 | 26 | v0.1, narrowly |
| S3 | 29 | 25 | v0.1 (see note) |
| D2 | 26 | 27 | v0.2, narrowly |
| S1 | 20 (full mode, reviewed) | 26 | v0.2 |
| D1 | 26 (full mode, reviewed) | 28 | v0.2, at half the length |
| Total | 156 | 161 | |

Note on S3: the test harness told the runner to paste the saved spreadsheet's contents into the reply file for grading, and the grader marked the reply down for that. That was a harness fault, not the plugin's; round 3 fixes the harness.

Main finding: v0.2 in plain chat, with no sub-agents at all, now beats v0.1's full multi-agent runs on the two big jobs, mostly because of the short answer first, the length limits and the extras done in place.

Remaining weaknesses: replies still end with "I can also..." offers; facts repeated between summary and body; guesses about causes stated as findings; problems flagged but not acted on (a partial month still in the headline, holiday fares flagged but weekday fares budgeted); language changes not explained; the first practical limit (what a plan does not cover, a reporting deadline) left out; checklists without owners or dates.

## Changes in version 0.3
- Act on problems you flag (leave a partial month out of trend figures; budget at peak prices).
- No "I can also..." or "Want me to...?" endings for small things.
- Unconfirmed causes written as possibilities; advice that depends on them made conditional.
- Include the first practical limit the person will hit (what a plan does not cover, the first deadline).
- Explain a change of language in one line; mark additions beyond the request.
- Keep the person's instruction when it is stricter than the rule; any "if you still want your version" route must be complete.
- Budget total plus buffer stays inside the person's budget; earliest sensible booking dates at peak times.
- Rules: read the official text before calling something unconfirmed; never stitch quotes; fallback order when official sites are down; plain meaning first, rule number after.
- Organisation checklists get a suggested owner and date.
- Plain chat: long documents go in an artifact; never paste a whole spreadsheet; check deciding facts first in case searches run out.
- Chat answer limits raised slightly (Standard 250 words, Deep 300) so a warning fits.

## Round 3: version 0.3 against version 0.2, blind, plain-chat mode

| Case | v0.2 | v0.3 | Better |
|---|---|---|---|
| S1 Parents' insurance | 27 | 28 | v0.3, at about 65% of the length |
| S2 Cold-chain memo | 28 | 28 | v0.2, narrowly |
| S3 Sales slipping | 26 | 28 | v0.3 (owners and dates on actions) |
| D2 Yogyakarta trip | 28 | 25 | v0.2 (see note) |
| Total | 109 | 109 | |

Note on D2: the v0.3 run hit the shared web-search limit partway through, so its return train and some opening hours stayed unconfirmed, and it used an outdated Monday rule for Borobudur. Version 0.3 now tells the model to check the deciding facts first in case searches run out.

Conclusion: scores have levelled off. Every case passes in plain-chat mode, mostly at 26 to 29 out of 30, and the remaining differences are within grader noise. Further rounds would mainly test grader noise, so iteration stopped here. A last small edit after round 3 (complete "your version" routes, conditional advice, check deciding facts first) was not retested.

## Overall, first version to last

| Case | v0.1 | Latest |
|---|---|---|
| Q1 | 25–27 | 29 |
| Q2 | 28 | not retested |
| S1 | 21 before review, 20–24 after | 28 |
| S2 | 25–28 | 28 |
| S3 | 28–29 | 28 |
| D1 | 23 before review, 25–26 after | 28 |
| D2 | 25–26 | 25–28 |

Ranges show different graders' scores for the same reply.

## Version 0.3.1: helper agents on Haiku
At the owner's request, the researcher, critic and fact-checker agents now set `model: haiku`, which follows the newest Haiku on the Anthropic API (Haiku 5.5 as of December 2026). Not retested: this build environment cannot run Haiku (no signed-in Claude Code, and its own helpers run on larger models only). The plain-chat results above do not use helper agents, so they are unaffected. Full-mode quality on Haiku helpers is untested.

## OpenAI version (built from version 0.3.1)
`openai/done-for-you/` is generated from the Claude version by `scripts/build_openai.py`: same eight skills, plus the researcher, critic and fact-checker as helper instructions. Helpers run on `gpt-6-luna`, OpenAI's newest efficient model as of December 2026. OpenAI plugins can hold skills but not agents, so the skills start the helpers on Luna themselves; optional Codex agent files are in `codex-agents/`.

Checks: all JSON and TOML files parse; skill descriptions are under 1,024 characters; no Claude-only wording is left. Codex itself could not be installed in this build environment, and GPT-6 Luna could not be run, so the OpenAI version has not been tried inside ChatGPT or Codex. One simulated ChatGPT-chat run (S2, cold-chain memo) followed the converted skills correctly; its trace led to two fixes: a short summary of each helper inside the skills, in case the helper files cannot be opened, and a fallback model if Luna is unavailable.

## Manager-level tests (v0.4)
A harder test set for the team report job, with its own rubric and log: `evals/manager/`.
Summary: 5 jobs, all pass in round 1 (28-31 of 35); after fixes, the three weakest were
re-run and graded blind against round 1 (89 -> 95 of 105); scores levelled at about 30-33.
