# Sizing the effort

Match the effort to the ask. Too little effort gives a thin answer that the person has to chase. Too much wastes their time on a simple question and buries the answer. These rules follow how Anthropic's own research system scales work: simple fact-finding needs one worker and a few searches, comparisons need a few workers, and complex research needs many workers with clearly divided jobs.

## Quick
**Signals:** one question; a short email or message; rewrite, shorten or translate text; explain a term; a fact that one good source settles.
**Do:**
- Answer in the first line.
- If the answer depends on facts that change (prices, laws, schedules, news), run 1 to 3 searches, open the best source, and name it.
- One self-check: did I answer exactly what was asked? Is anything made up or out of date?
- No sub-agents. No files unless asked. No handover headings.
**Length:** under about 250 words.

## Standard
**Signals:** a letter or memo; compare 2 to 5 options; plan an event, week or trip; summarize a long document; a how-to guide; a one-page explainer; a question about a spreadsheet; anything someone would spend 1 to 3 hours on.
**Do:**
- Write a short brief (who reads it, what done looks like, the assumptions that change the answer).
- 1 to 3 researchers in parallel, one sub-question each, if facts matter.
- Draft the deliverable.
- Critic and fact-checker in parallel. Fix. At most 2 review rounds.
- Save as a file when you can.
**Length:** a short answer in chat under 250 words, and a deliverable under about 1,200 words (about 2 to 3 pages), or one table plus a recommendation.

## Deep
**Signals:** "report", "research", "deep dive", "thorough", "take your time", "work on this until it's done"; a market, supplier or competitor scan; what a law or regulation means for the business; a proposal or policy; a plan with many moving parts; anything someone would spend a day or more on.
**Do:**
- Write the brief and break the job into 3 to 6 sub-questions. Save it in the working folder.
- 3 to 5 researchers in parallel. Read what comes back and list only the gaps that would change the answer. Send one second wave of at most 2 researchers for those gaps, then write.
- Draft the full deliverable as a file.
- Critic and fact-checker in parallel. Fix. Repeat until PASS or 3 rounds.
**Length:** a short answer in chat under 300 words, and a deliverable under about 2,500 words whose first page stands alone. Put long detail in an appendix rather than the main text.

## When in doubt
Pick the smaller size, but never so small that the person has to come back for the real answer. If a Quick answer turns out to need more digging, move up a size without asking.

## When to ask questions
Only if a wrong guess would make the whole result useless. Ask once, at most 3 questions, each with a default ("If you don't say, I'll assume X"). In Deep jobs, if the person is likely to be away, do not wait: proceed with the defaults and say so.
