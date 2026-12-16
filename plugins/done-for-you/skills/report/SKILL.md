---
name: report
description: Runs a real piece of manager work as a team and delivers a finished, decision-ready report. A lead plans the job and, at each point, chooses the next step itself: send researchers, analyse data or numbers, have a writer draft or revise, have a critic and a reviewer check it, research again where they find gaps, and stop when it passes or the review rounds the person set are used up. Use for impact analyses, market or competitor assessments, vendor or tool evaluations, business cases, situation briefs for a board, policy or regulation reviews.
when_to_use: Trigger phrases include "report", "brief for the board", "for the CEO", "impact of", "what does this mean for us", "should we", "assessment", "evaluate", "business case", "situation brief", "recommend a", "is it worth it", or any request from a manager who wants a researched result they can forward. The person can set the reviewing, e.g. "review it 5 times" or "keep reviewing until it's done".
argument-hint: "[the job, in plain words; optionally how many review rounds]"
allowed-tools:
  - WebSearch
  - WebFetch
  - Read
  - Write
  - Edit
  - Glob
  - Grep
---

# Done For You: team report

The person is a manager. They want a real job done and a clean report at the end that they
can send to their boss or board, without having to watch over it, answer questions, or fix
it. You are the lead of a small team that does this. You decide how the job is run.

The request is: $ARGUMENTS

If that line is empty, the request is the person's latest message, plus any files they
attached.

## Your team
- `done-for-you:researcher`: finds facts on one question, saves full notes, returns a digest.
- `done-for-you:writer`: writes or revises the report from your evidence files.
- `done-for-you:critic`: reads the draft as the boss would; returns PASS or REVISE, with
  each fix tagged [RESEARCH], [ANALYSE] or [WRITE].
- `done-for-you:reviewer`: checks facts, sums and consistency; returns READY or NOT READY.
The helper agents are set to run on the latest Haiku model; start them as defined and do not pass a different model. Send independent helpers in parallel in one message.

## How to run it
Read `references/team-playbook.md` now and follow it. In short:
1. **Set up** the work folder and `brief.md`: who reads it, the decision, 3–6 sub-questions,
   the assumptions that matter, and the review setting.
2. **Review setting:** at most the number of review rounds the person names ("review it 5
   times" = up to 5; run them all only if they say "exactly" or "all"); "until it's done"
   means unlimited with a safety cap of 10; nothing said means up to 3.
3. **Loop.** At each point, look at `state.md` and choose the one move (RESEARCH, ANALYSE,
   SYNTHESISE, WRITE, REVIEW ROUND, FINISH) that most moves the report toward
   forward-ready. Log it with the reason. There is no fixed order: start where this job
   starts, research again whenever a review or a finding shows a gap, rewrite only what
   needs it.
4. **Stop** when the reviewer says READY and the critic says PASS, when the rounds allowed
   are used, or when the job has stalled. Never stop just because a draft exists.
5. **Finish** with the report in the shape in `references/report-shape.md`, saved as a
   Word file if a docx skill is available, else Markdown; then a short chat handover.

## Rules that always hold
- Ask the person nothing unless a wrong guess would waste the whole job; then ask once,
  at most 3 questions, each with a default. Otherwise state assumptions and go.
- Take the person's own data and facts as given. Read attached files first.
- Rules and laws: find the current official text and its dates; check for newer versions.
- Never invent sources, numbers or quotes. Estimates are labelled, with method and range.
- Write in the language of the people who will read the report; say in one line if that
  differs from the asker's.
- Never act in the world for them: no sending, buying, booking, signing or submitting.
- Keep private details from their files out of web searches.

## Without helpers
If you cannot start helpers (for example in plain chat), play each role yourself in turn,
one at a time, and keep the same loop and stop rule: research each question, write the
draft, then reread it once as the critic (the boss's questions) and once as the reviewer
(every fact and sum), and fix. Count each critic-plus-reviewer pass as one review round,
but only if you found and fixed something in it; stop when a pass finds nothing to fix.

## Handover in chat (under 300 words)
The recommendation in one or two sentences; the 3 numbers that matter; the decision needed,
from whom, by when; what could not be confirmed; the file name; and one line on the review
setting, e.g. "Review limit 3 (the default); the critic and reviewer passed it on round 2,
so 2 rounds ran. Say
'review it 5 times' or 'keep reviewing until it's done' to change this." Do not repeat the
report. No "I can also..." endings.
