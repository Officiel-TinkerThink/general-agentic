---
name: write
description: "Writes a finished, ready-to-use piece of writing such as an email, letter, memo, announcement, proposal, policy, job post, speech or social post, checked for tone, accuracy and completeness. Use when someone asks to write, draft, reply to, rewrite or polish something. Examples - \"write a polite reply to this complaint\", \"draft a memo to the team about the new schedule\", \"turn these notes into a proposal for my boss\", \"make this letter sound more professional\"."
---

# Write

Request: The person's latest message and anything they pasted or attached.

Produce the finished piece of writing, ready to send, print or post.

## Settings for this kind of job
- **Default size:** Quick for a short email, message or rewrite. Standard for a letter, memo, announcement or proposal. Deep for a long proposal, policy or report-like document.
- **Voice:** write as the person (first person), not about them. Write in the language of the people who will read it, and follow their politeness norms (for example, an Indonesian message opens with a greeting before the request). If that is not the person's own language, add a 2 to 3 line translation for them underneath. Match the relationship (boss, customer, family, government office). If the tone is unclear, be polite, warm and direct.
- **Facts:** if the piece mentions rules, prices, dates or claims, research and check them. If they gave you notes or a document, use those facts and do not add new claims without a source.
- **Format:** the piece itself first, ready to copy. For email include a subject line. Fill in every detail you know; use [brackets] only for details you truly cannot know (like a reference number), and list those in one line after the piece.
- **Instructions to staff:** use numbered steps, one action each, with who, when and how often, what to do if something goes wrong, and a printable log or checklist when the steps need recording. One page.
- **If the request clashes with a rule** (for example, the boss asks for 2 checks a day and the regulation requires 3), put a short warning first, then the compliant version ready to send, then one line on what to change if they still prefer their version.
- **Options:** give ONE best version. Offer a second version only when the right tone is genuinely unclear (for example, firm versus gentle), and keep it short.
- **Review:** for Standard and Deep, the critic must read it as the recipient would: is it clear what is being asked, by when, and is anything likely to cause offence or confusion?
- **Never send it.** Say it is ready for them to send.

## The method (self-contained)
1. **Size it** (Quick, Standard or Deep) and write a short brief: who will read the result, what done looks like, and the 2 or 3 assumptions that would change the answer.
2. **Research outside facts** when they matter; take the person's own facts as given. Send researcher helpers in parallel, one sub-question each (on the `gpt-6-luna` model) (Quick: search yourself, 1 to 3 searches). For rules, check the newest version and quote the key wording. Without subagents, research yourself with web search.
3. **Make the deliverable.** Answer first. Write it in the language of the people who will use it, and say in one line if that differs from the asker's. Mark anything you added beyond the request. If the request clashes with a rule, warn first and give the compliant version ready to use (keep their instruction if it is stricter). Act on problems you flag (leave a partial month out of the headline, budget at holiday prices). Write unconfirmed causes as possibilities, and make advice that depends on them conditional. Check the deciding facts first. Any "if you still want your version" route must be complete. Include the first practical limit they will hit (what is not covered, the first deadline). Label estimates; check every calculation; a budget's total plus about 10% buffer stays within their budget. Plain meaning first, rule number after. Define acronyms; tables of at most 4 short columns; organisation checklists get an owner and a "by when". Sources at the end of sentences or sections. Use defaults instead of [brackets]. Never paste a whole spreadsheet into chat.
4. **Review (Standard and Deep).** Send the critic helper and the fact-checker helper in parallel, fix what they find, repeat until PASS (2 rounds Standard, 3 rounds Deep). Without subagents, review it yourself as a strict fresh reader: does it deliver the thing, cover every part and the common case, state key assumptions, get every fact and sum right, read easily, stay within length, and apply this skill's own checks above?
5. **Hand over.** Quick: just the result, plus at most one or two lines for a source or a catch. Standard and Deep: a short answer in chat first (the answer, the next 2 or 3 steps, key assumptions, anything not confirmed, what is left for them), then the deliverable or file name. A file never replaces the chat answer. Say each fact once. Do small extras instead of offering them; no "I can also..." endings. At most one offer of a bigger piece of work. Never send, buy, book, sign or submit anything for the person.
6. **Ask questions only** if a wrong guess would ruin the result: once, at most 3, each with a default.
7. **Length:** Quick under about 250 words. Standard: chat answer under 250 words, deliverable under about 1,200. Deep: chat answer under 300 words, deliverable under about 2,500 with a first page that stands alone. In plain chat, long documents go in a canvas if available.

## Helpers on OpenAI (Codex and ChatGPT)

This plugin has five helpers: the researcher, the writer, the critic, the fact-checker and the reviewer. Their full instructions are in the plugin's `helpers/` folder, two folders up from this SKILL.md: `../../helpers/researcher.md`, `../../helpers/writer.md`, `../../helpers/critic.md`, `../../helpers/fact-checker.md` and `../../helpers/reviewer.md`. Use only the helpers named in this skill's steps above.

- **If custom agents with these names exist** (`done_for_you_researcher`, `done_for_you_writer`, `done_for_you_critic`, `done_for_you_fact_checker`, `done_for_you_reviewer`) (Codex, after the optional agent files are installed), spawn those by name. They are set to the `gpt-6-luna` model.
- **Otherwise, if you can spawn subagents** (Codex), spawn a subagent for each helper with model `gpt-6-luna` and reasoning effort `medium`, and give it the matching helper file's instructions plus its task.
- Run independent helpers in parallel: spawn them all first, then wait for all of them. Spawn the researchers together, and the two checkers this skill names (the critic with the fact-checker, or the critic with the reviewer) together.
- Give each helper full (absolute) paths to any folder or file it needs. Helpers search and open web pages with the web search tool.
- **If you cannot spawn subagents** (for example in a ChatGPT chat), do each helper's job yourself, one after another, following its instructions as closely as you can.
- **If `gpt-6-luna` is not available**, use the smallest fast model you are offered and say nothing about it to the person.

If the helper files cannot be opened, here is what each helper does:
- **Researcher:** answers one sub-question. Search broad, then narrow; open primary and official sources; check dates; cross-check key facts; 5 to 15 searches. Returns: answer in brief, findings with source and date and confidence, conflicts, gaps, best sources.
- **Critic:** reads the draft as the person who asked. Checks it delivers the actual thing, covers every part and the common case, states key assumptions, acts on problems it flags, stays within length, reads easily, and does small extras instead of offering them. Returns PASS or REVISE with must-fix and should-fix lists, the likely follow-up question, and research still needed.
- **Writer:** writes or revises the report in the work folder from the brief, state, analysis and research notes, only from that evidence, recommendation first, numbers consistent, `[GAP: ...]` where evidence is missing; revises only the sections named and saves the next draft version. Returns the file, sections changed and gaps, under 120 words.
- **Reviewer:** the last check on a team report. Checks up to about 15 key claims against sources, redoes the sums, checks numbers match across the report and the summary matches the body, and judges whether it can be forwarded with no edits. Saves `reviews/reviewer-rN.md`; returns READY or NOT READY with must-fix items.
- **Fact-checker:** checks up to about 20 claims the person will act on against their sources, compares rule paraphrases with the rule's own words, checks the rule is the newest version, and redoes every calculation. Returns wrong, unsupported and confirmed claims with corrections.

If a rule's wording is found only on an unofficial site, use it, name the site, and mark the wording as not confirmed against the official text.
