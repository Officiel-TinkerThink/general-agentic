# Manager-level evaluation log (v0.4)

## Why this set exists
The owner found the first test jobs (evals/cases.md) too simple. The real users are
managers who want a real job done and a report they can forward. So v0.4 adds a team job
(`/done-for-you:report`, also reached from `do`, `research` and `decide`) and this harder
test set: five jobs in `cases.md`, scored on `rubric.md` (7 criteria, 35 points, pass 28+).

## What changed in the plugin (v0.4.0)
- New `report` skill and `references/team-playbook.md` + `references/report-shape.md`.
- New helpers: `writer` and `reviewer` (both `model: haiku`). Researcher now saves full
  notes to the work folder and returns a short digest. Critic tags each fix
  [RESEARCH] / [ANALYSE] / [WRITE] so the lead knows who fixes it.
- No fixed workflow. The lead keeps `state.md` and, at each point, chooses one move
  (RESEARCH, ANALYSE, SYNTHESISE, WRITE, REVIEW ROUND, FINISH) by asking what most stands
  between the draft and a forward-ready report, and logs the move and the reason.
- Review rounds set by the user: a number ("review it 5 times") = up to that many;
  "until it's done" = unlimited with a safety cap of 10; nothing said = 3. The handover
  always says which setting was used.

## How the runs were done
Each run was a separate agent acting as the lead, reading the skill and agent files. No
nested agents were available in this test environment, so every run took the skill's
"Without helpers" path: the lead played each role in turn, re-reading that role's file
first and working only from the work folder. Real Claude Code / Cowork runs start the
helpers as separate Haiku agents; that path could not be run here (no Haiku access).
Web searches were capped at 20 per job. Grading was by separate agents that did not see
the work folders; round 2 was graded blind as X/Y pairs (key in round-2/blind-key.json).

## Round 1 (v0.4.0): the paths the lead chose
| Job | Entry | Moves chosen | Review rounds | Searches |
|---|---|---|---|---|
| M1 board brief from data | /report | SETUP, ANALYSE, ANALYSE, RESEARCH x5, SYNTHESISE, WRITE, REVIEW 1, RESEARCH, ANALYSE, WRITE, REVIEW 2, WRITE, REVIEW 3, FINISH | 3 (default) | 15 |
| M2 new CDOB rule impact | /do | SETUP, RESEARCH, SYNTHESISE, RESEARCH, SYNTHESISE, RESEARCH (fees), RESEARCH (costs), SYNTHESISE, ANALYSE, WRITE, REVIEW 1, ANALYSE, WRITE, REVIEW 2, RESEARCH (certificate validity), WRITE, REVIEW 3, FINISH | 3 (default) | 10 |
| M3 medical devices entry | /report | SETUP, RESEARCH x3 waves, ANALYSE, SYNTHESISE, WRITE, REVIEW 1, RESEARCH (licences in one company, e-catalogue), ANALYSE, WRITE, REVIEW 2, WRITE, REVIEW 3, FINISH | 3 (default) | 17 |
| M4 warehouse system | /report | SETUP, RESEARCH, ANALYSE, WRITE, REVIEW 1, RESEARCH (D365 batch/expiry), ANALYSE, WRITE, REVIEW 2, RESEARCH (local references), WRITE, REVIEW 3, WRITE, REVIEW 4, ANALYSE (exchange rate), WRITE, REVIEW 5, FINISH | 5 (asked "5 times") | 20 |
| M5 4-day week pilot | /do | SETUP, RESEARCH (law), RESEARCH (evidence), RESEARCH (pay), ANALYSE, SYNTHESISE, WRITE, REVIEW 1, ANALYSE, WRITE, REVIEW 2, WRITE, REVIEW 3, WRITE, REVIEW 4, FINISH | 4 of cap 10 ("until it's really done"; passed on round 4) | 11 |

The paths differ in the way the jobs differ: M1 started from the data; M2 ran four research
steps on the rule before analysing; M4 went back to research after reviews (a vendor gap,
local references) and re-ran the cost model when the reviewer caught a stale exchange rate
in round 4; M5 stopped itself at round 4 of an unlimited setting once both checks passed.
`do` correctly routed M2 and M5 to the team job. Full step logs: round-*/M*/work/log.md.

## Round 1 scores (two graders)
| Job | Score /35 | Pass |
|---|---|---|
| M1 | 31 | yes |
| M2 | 28 | yes (borderline) |
| M3 | 28 | yes (borderline) |
| M4 | 30 | yes |
| M5 | 30 | yes |
Common weaknesses: notes on how the work was done left in the report ("as requested",
"the text we could read", "added beyond the request"); key rules resting on consultant or
news pages; cost inputs with no stated basis; executive summaries over one page; money
asked for before the facts it rests on were confirmed; a plan written as if done.

## Fixes (v0.4.1)
Playbook: official text for rules (one more research step if only secondary sources);
every money input sourced or with a stated basis, and savings estimated as well as costs;
compare with a yardstick; include local options; per-unit figures when company size is
unknown; stage the money ask when it rests on something unconfirmed; a number of review
rounds is a maximum (stop early when both checks pass). Report shape: executive summary 450
words or fewer; assumptions table; tense rule; a list of process phrases to remove. Critic
and reviewer check all of these. `do`: in a team report, additions are mentioned in the
chat handover, not the report.

## Round 2 (v0.4.1) on the three weakest jobs, blind pairs (one grader)
| Job | Round 1 | Round 2 | Grader preferred |
|---|---|---|---|
| M2 | 30 | 32 | round 2 |
| M3 | 31 | 30 | round 1 |
| M4 | 28 | 33 | round 2 |
Totals 89 -> 95. All six pass. Scores are now level at about 30-33; differences between
graders on the same report (M2 round 1: 28 and 30; M3 round 1: 28 and 31) are as large as
the round-to-round change on M3.

Found in round 2: both M2 runs applied a 20-day deadline from the manufacturing (CPOB)
chapter to distribution (CDOB keeps 40 working days); M3 round 2 had low/high columns in
the wrong order, actions dated before their approval, and process talk in its sources
section.

## Fixes (v0.4.2), not re-run
Reviewer checks that a quoted article applies to the right chapter, activity and business
type; ranges run in order; no action before its approval. Finish step scans the final text
for process words. Not re-run because scores had levelled and each fix targets one
specific error the graders named.

## Not tested
- Helpers as separate Haiku agents (environment has no Haiku access and no nested agents).
- The OpenAI version running jobs on GPT models: needs an OpenAI sign-in, and this test machine cannot reach OpenAI. Install and skill loading were tested in the real Codex CLI on 16 Dec 2026; see evals/openai/log.md.
