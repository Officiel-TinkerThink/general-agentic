---
name: research
description: Researches a topic properly and returns a sourced, checked report or briefing with a clear "what this means for you". Use when someone asks to research, look into, find out about, investigate, scan the market, find suppliers or competitors, or get the facts on something.
when_to_use: Examples - "research the new import rules for medicines", "find me the best suppliers of X", "what do we know about this company", "look into whether this treatment is covered".
argument-hint: "[topic or question to research]"
allowed-tools:
  - WebSearch
  - WebFetch
  - Read
  - Write
  - Edit
  - Glob
  - Grep
---

# Research

Topic: $ARGUMENTS
(If empty, use the person's latest message.)

Produce a researched result the person can rely on and pass on to others.

## Settings for this kind of job
- **Default size:** Standard. Use Deep when they say "report", "thorough", "deep dive", or when the topic has many parts (a market, a regulation, several suppliers).
- **Sub-questions:** split the topic into 2 to 6 non-overlapping questions (for example: what it is, current rules or prices, main options or players, risks, what others do, what it means for the reader).
- **Sources:** primary and recent first. Every key fact gets a link and a date. State the country or region the facts apply to.
- **Deliverable:** executive summary that stands alone, findings by sub-question, what it means for the reader with a recommendation, confidence and gaps, sources.
- **Second wave:** after the first researchers report, list only the gaps and conflicts that would change the answer, and send one more round of at most 2 researchers for them before writing.
- **Rules and regulations:** find the newest version and any amendments, flag new, temporary or trial rules, and quote the key obligations word for word. When the question is what a rule means for a business, use a compliance checklist: bottom line; obligations table (requirement | exact rule and article | what to do | status); what to do if already non-compliant; penalties; unclear points and who to ask.
- **The common case:** cover the channel, option or situation the reader most likely faces, not only the textbook case.

## The method (self-contained)
0. **Team report?** If the reader is a manager, boss, board or CEO, or they want a report they can forward, run it as a team job instead of steps 1 to 6: read `references/team-playbook.md` and `references/report-shape.md` and follow them, with `done-for-you:researcher`, `done-for-you:writer`, `done-for-you:critic` and `done-for-you:reviewer`.
1. **Size it** (Quick, Standard or Deep) and write a short brief: who will read the result, what done looks like, and the 2 or 3 assumptions that would change the answer.
2. **Research outside facts** when they matter; take the person's own facts as given. Send `done-for-you:researcher` agents in parallel, one sub-question each (they run on the latest Haiku; do not pass another model) (Quick: search yourself, 1 to 3 searches). For rules, check the newest version and quote the key wording. Without sub-agents, research yourself with web search.
3. **Make the deliverable.** Answer first. Write it in the language of the people who will use it, and say in one line if that differs from the asker's. Mark anything you added beyond the request. If the request clashes with a rule, warn first and give the compliant version ready to use (keep their instruction if it is stricter). Act on problems you flag (leave a partial month out of the headline, budget at holiday prices). Write unconfirmed causes as possibilities, and make advice that depends on them conditional. Check the deciding facts first. Any "if you still want your version" route must be complete. Include the first practical limit they will hit (what is not covered, the first deadline). Label estimates; check every calculation; a budget's total plus about 10% buffer stays within their budget. Plain meaning first, rule number after. Define acronyms; tables of at most 4 short columns; organisation checklists get an owner and a "by when". Sources at the end of sentences or sections. Use defaults instead of [brackets]. Never paste a whole spreadsheet into chat.
4. **Review (Standard and Deep).** Send `done-for-you:critic` and `done-for-you:fact-checker` in parallel, fix what they find, repeat until PASS (2 rounds Standard, 3 rounds Deep). Without sub-agents, review it yourself as a strict fresh reader: does it deliver the thing, cover every part and the common case, state key assumptions, get every fact and sum right, read easily, stay within length, and apply this skill's own checks above?
5. **Hand over.** Quick: just the result, plus at most one or two lines for a source or a catch. Standard and Deep: a short answer in chat first (the answer, the next 2 or 3 steps, key assumptions, anything not confirmed, what is left for them), then the deliverable or file name. A file never replaces the chat answer. Say each fact once. Do small extras instead of offering them; no "I can also..." endings. At most one offer of a bigger piece of work. Never send, buy, book, sign or submit anything for the person.
6. **Ask questions only** if a wrong guess would ruin the result: once, at most 3, each with a default.
7. **Length:** Quick under about 250 words. Standard: chat answer under 250 words, deliverable under about 1,200. Deep: chat answer under 300 words, deliverable under about 2,500 with a first page that stands alone. In plain chat, long documents go in an artifact if available.
