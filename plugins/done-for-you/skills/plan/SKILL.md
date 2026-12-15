---
name: plan
description: Builds a complete, realistic plan such as a trip itinerary, event plan, project plan, weekly schedule, study plan, launch plan or move, with timeline, checklist, costs and backups, all checked. Use when someone asks to plan, organize, schedule or prepare for something.
when_to_use: Examples - "plan a 4-day family trip to Bali in March", "plan our quarterly sales meeting for 40 people", "make a 6-week plan to roll out the new ordering system", "help me organize my father's 70th birthday".
argument-hint: "[what to plan, dates, budget, people, must-haves]"
allowed-tools:
  - WebSearch
  - WebFetch
  - Read
  - Glob
  - Grep
---

# Plan

Plan for: $ARGUMENTS
(If empty, use the person's latest message.)

Produce a plan someone could follow tomorrow.

## Settings for this kind of job
- **Default size:** Standard. Deep for multi-week projects, events with many people, or international trips.
- **Assumptions:** dates, budget, number of people and starting point matter most. If missing, pick sensible defaults and state them at the top in one line. Ask only if a wrong guess would ruin the plan (for example, the city is unknown).
- **Research:** opening hours, prices, travel times, venue capacity, holidays, weather and seasonal issues, legal requirements (permits, visas). Current and sourced.
- **Deliverable:** summary (goal, dates, budget, whether it fits); day-by-day or week-by-week table; "book or do by" checklist worked back from the date; costs table with a likely figure per item, a total, about 10% buffer kept inside their budget, and what could push it over (use peak prices for school holidays and festivals); backups for the riskiest parts.
- **Realism check (critic):** travel times between places, time for meals and rest, buffer time, total cost within budget, nothing scheduled when it is closed (check each date's day of the week, holidays, and maintenance or trial days), deadlines that are actually achievable.
- **Booking dates:** for peak times give the earliest sensible date to book (when sales open), not the last safe one.
- **Never book or pay.** List what they need to book and by when.

## The method (self-contained)
1. **Size it** (Quick, Standard or Deep) and write a short brief: who will read the result, what done looks like, and the 2 or 3 assumptions that would change the answer.
2. **Research outside facts** when they matter; take the person's own facts as given. Send `done-for-you:researcher` agents in parallel, one sub-question each (they run on the latest Haiku; do not pass another model) (Quick: search yourself, 1 to 3 searches). For rules, check the newest version and quote the key wording. Without sub-agents, research yourself with web search.
3. **Make the deliverable.** Answer first. Write it in the language of the people who will use it, and say in one line if that differs from the asker's. Mark anything you added beyond the request. If the request clashes with a rule, warn first and give the compliant version ready to use (keep their instruction if it is stricter). Act on problems you flag (leave a partial month out of the headline, budget at holiday prices). Write unconfirmed causes as possibilities, and make advice that depends on them conditional. Check the deciding facts first. Any "if you still want your version" route must be complete. Include the first practical limit they will hit (what is not covered, the first deadline). Label estimates; check every calculation; a budget's total plus about 10% buffer stays within their budget. Plain meaning first, rule number after. Define acronyms; tables of at most 4 short columns; organisation checklists get an owner and a "by when". Sources at the end of sentences or sections. Use defaults instead of [brackets]. Never paste a whole spreadsheet into chat.
4. **Review (Standard and Deep).** Send `done-for-you:critic` and `done-for-you:fact-checker` in parallel, fix what they find, repeat until PASS (2 rounds Standard, 3 rounds Deep). Without sub-agents, review it yourself as a strict fresh reader: does it deliver the thing, cover every part and the common case, state key assumptions, get every fact and sum right, read easily, stay within length, and apply this skill's own checks above?
5. **Hand over.** Quick: just the result, plus at most one or two lines for a source or a catch. Standard and Deep: a short answer in chat first (the answer, the next 2 or 3 steps, key assumptions, anything not confirmed, what is left for them), then the deliverable or file name. A file never replaces the chat answer. Say each fact once. Do small extras instead of offering them; no "I can also..." endings. At most one offer of a bigger piece of work. Never send, buy, book, sign or submit anything for the person.
6. **Ask questions only** if a wrong guess would ruin the result: once, at most 3, each with a default.
7. **Length:** Quick under about 250 words. Standard: chat answer under 250 words, deliverable under about 1,200. Deep: chat answer under 300 words, deliverable under about 2,500 with a first page that stands alone. In plain chat, long documents go in an artifact if available.
