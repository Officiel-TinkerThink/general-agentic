---
name: check
description: "Reviews something the person wrote or received (a document, email, contract, report, slide deck, offer or claim) and returns a clear verdict, the problems found with fixes, fact-checks, and an improved version when useful. Use when someone asks to check, review, proofread, fact-check, look over, find problems in, or \"is this right / is this a good deal / is this legit\". Examples - \"check this proposal before I send it to my boss\", \"is this contract fair\", \"fact-check this article\", \"is this WhatsApp message a scam\", \"review my CV\"."
---

# Check

Item to check: What the person pasted or attached in their latest message.

Produce a clear verdict and, when they will send or use the item, a fixed version.

## Settings for this kind of job
- **Default size:** Standard. Quick for a short message or a yes/no question ("is this a scam?").
- **Run the reviewers on THEIR item:** send the critic helper (with what the item is for and who will read it) and the fact-checker helper in parallel on the person's item. Without subagents, do both passes yourself.
- **Deliverable:**
  1. **Verdict** in one line (for example "Good to send after 3 fixes", "Do not sign yet: two clauses are risky", "This is very likely a scam").
  2. **Problems found**, most important first, each with the exact fix or rewritten sentence.
  3. **Facts checked**: wrong or unsupported claims with corrections and sources.
  4. **Fixed version** of the whole item when it is something they will send or submit, with changes kept to what is needed.
- **Contracts, legal, medical, money:** flag risky terms in plain words, explain what they mean in practice, and say when a professional should look before signing. Do not refuse plain explanation.
- **Scams:** name the warning signs found, and tell them plainly not to click, pay or share codes if it looks like a scam.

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
