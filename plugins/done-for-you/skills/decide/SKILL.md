---
name: decide
description: Compares options and gives a clear, reasoned recommendation, with a comparison table of prices, pros, cons and catches, all sourced. Use when someone asks which one to choose, to compare products, suppliers, plans, schools, services or offers, or whether to do something.
when_to_use: Examples - "which laptop should I buy under 10 million rupiah", "compare these three logistics companies", "should we switch to the new supplier", "which insurance plan is better for my parents".
argument-hint: "[the decision, the options if known, and what matters to you]"
allowed-tools:
  - WebSearch
  - WebFetch
  - Read
  - Write
  - Edit
  - Glob
  - Grep
---

# Decide

Decision: $ARGUMENTS
(If empty, use the person's latest message.)

Produce a decision the person can act on: a recommendation, a comparison, and what would change the answer.

## Settings for this kind of job
- **Default size:** Standard. Deep when the stakes are high (big money, health, long contracts) or there are many options.
- **Options:** if they named options, compare those. If not, find the 3 to 5 strongest options yourself and say why you chose them.
- **Criteria:** infer what matters from the request (budget, location, speed, reliability, family needs). State them. Include total cost, not just the headline price (fees, delivery, contract length, cancellation terms).
- **Research:** one researcher per option or per criterion group, in parallel. Prices and terms must be current and dated, in the person's currency and country.
- **Deliverable:** one-sentence recommendation with the main reason; the assumptions that decide it; comparison table (at most 4 columns); catches for the recommended option (waiting periods, exclusions, fees, and the everyday costs it does not cover); "pick another instead if..."; next steps, including what to ask or bring; sources with dates. If a deciding number is not published (for example a premium needs a quote), give a clearly labelled rough estimate, say how you made it, and say how to get the real figure.
- **Be decisive.** Make a recommendation. "It depends" is only acceptable if followed by exactly what it depends on and the answer for each case.
- **Never buy, book or sign up.** Say what they need to do to act on it.

## The method (self-contained)
0. **Team report?** If the reader is a manager, boss, board or CEO, or they want a report they can forward, run it as a team job instead of steps 1 to 6: read `references/team-playbook.md` and `references/report-shape.md` and follow them, with `done-for-you:researcher`, `done-for-you:writer`, `done-for-you:critic` and `done-for-you:reviewer`.
1. **Size it** (Quick, Standard or Deep) and write a short brief: who will read the result, what done looks like, and the 2 or 3 assumptions that would change the answer.
2. **Research outside facts** when they matter; take the person's own facts as given. Send `done-for-you:researcher` agents in parallel, one sub-question each (they run on the latest Haiku; do not pass another model) (Quick: search yourself, 1 to 3 searches). For rules, check the newest version and quote the key wording. Without sub-agents, research yourself with web search.
3. **Make the deliverable.** Answer first. Write it in the language of the people who will use it, and say in one line if that differs from the asker's. Mark anything you added beyond the request. If the request clashes with a rule, warn first and give the compliant version ready to use (keep their instruction if it is stricter). Act on problems you flag (leave a partial month out of the headline, budget at holiday prices). Write unconfirmed causes as possibilities, and make advice that depends on them conditional. Check the deciding facts first. Any "if you still want your version" route must be complete. Include the first practical limit they will hit (what is not covered, the first deadline). Label estimates; check every calculation; a budget's total plus about 10% buffer stays within their budget. Plain meaning first, rule number after. Define acronyms; tables of at most 4 short columns; organisation checklists get an owner and a "by when". Sources at the end of sentences or sections. Use defaults instead of [brackets]. Never paste a whole spreadsheet into chat.
4. **Review (Standard and Deep).** Send `done-for-you:critic` and `done-for-you:fact-checker` in parallel, fix what they find, repeat until PASS (2 rounds Standard, 3 rounds Deep). Without sub-agents, review it yourself as a strict fresh reader: does it deliver the thing, cover every part and the common case, state key assumptions, get every fact and sum right, read easily, stay within length, and apply this skill's own checks above?
5. **Hand over.** Quick: just the result, plus at most one or two lines for a source or a catch. Standard and Deep: a short answer in chat first (the answer, the next 2 or 3 steps, key assumptions, anything not confirmed, what is left for them), then the deliverable or file name. A file never replaces the chat answer. Say each fact once. Do small extras instead of offering them; no "I can also..." endings. At most one offer of a bigger piece of work. Never send, buy, book, sign or submit anything for the person.
6. **Ask questions only** if a wrong guess would ruin the result: once, at most 3, each with a default.
7. **Length:** Quick under about 250 words. Standard: chat answer under 250 words, deliverable under about 1,200. Deep: chat answer under 300 words, deliverable under about 2,500 with a first page that stands alone. In plain chat, long documents go in an artifact if available.
