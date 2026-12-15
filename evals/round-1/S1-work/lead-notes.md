# Lead notes: problems with the skill instructions at Step 4 (Make the thing)

These notes are from working case S1, health insurance for parents aged 65 and 68, using done-for-you `decide` with `do` Step 4 and its references.

## Unclear or conflicting

1. **The two skills give different shapes for a decision.**
   - The `decide` skill lists five parts: recommendation, table, "pick B instead if...", catches and risks, sources.
   - `deliverables.md` → "Comparison or decision" lists only four, and has no "catches and risks" section.
   - I followed `decide`'s list. The reference file should match it.
2. **The decision shape has no "next steps / how to act on it" section, which this case needed most.**
   - For this ask, the most useful part of the document is the ordered steps, the rule for judging the quotes, and the questions to ask the agent.
   - `decide` says "Say what they need to do to act on it", but the deliverable shape has no slot for it. I added one.
   - Suggestion: add "6. What to do next (steps, and questions to ask the seller)" to the Comparison shape.
3. **There is no guidance for when the deciding number cannot be found.**
   - `decide` says "Be decisive"; the quality bar says "nothing invented".
   - No premium exists in public for ages 65 to 70, so I could not compare on price, which is the obvious key criterion.
   - I resolved it with three things:
     - a conditional recommendation: which plan to quote first;
     - a decision rule to apply once the quotes arrive;
     - the published reference points, each labelled.
   - That pattern (recommend the next action, and give the rule for the final choice) should be written into `decide`. Without it, a lead may either invent a price or fall back to "it depends".
4. **"Ask questions only if a wrong guess would ruin the result" gives no help with unknowns that change the answer.**
   - The parents' existing illnesses decide whether insurance is worth buying at all.
   - A wrong guess would ruin the result, so the rule seems to say "ask". But asking makes a non-technical person babysit the job.
   - I branched in the document instead ("buy if... / health fund instead if...").
   - The skill should say plainly: prefer branching on the unknown inside the deliverable over asking, when each branch fits in one or two lines.
5. **There is no rule for the lead's own estimates.**
   - The researcher offered an unsourced, low-confidence estimate ("several times the age-35 figure").
   - The quality bar bans invented numbers but says nothing about labelled judgment.
   - I kept only a qualitative judgment ("noticeably more than both"), marked "My judgment, not a published figure", and dropped the multiplier.
   - A one-line rule would help: judgments are allowed if labelled and not numeric unless sourced.
6. **The file format is ambiguous.**
   - Step 4 says to save a Word document if the docx skill is available. Cowork has that skill, and also a Claude Docs connector that the session prefers for documents.
   - Which comes first: docx, Claude Docs, or Markdown? I was told Markdown here, but a real run would hit this.
7. **"Sources on every important fact" conflicts with "plain language / easy to use" for a non-technical reader.**
   - Inline links on every bullet make the document heavy.
   - There is no guidance on citation style: inline, per-section, or footnote.
   - I used short inline links on key facts plus a full dated list at the end. The skill should name a default style.
8. **Confidence levels have nowhere to go.**
   - The researchers return high, medium and low confidence. The quality bar only offers "unconfirmed".
   - Medium-confidence items needed hand-written softening, for example "a statement, not measured data" or "the Ministry has not confirmed this".
   - Suggestion: add "say where a claim is someone's statement rather than data".
9. **Language guidance is too narrow.**
   - The quality bar says to match the person's language. This person wrote in English, but the agents, the product documents (RIPLAY) and probably the parents use Indonesian.
   - Nothing covers local terms. I put key Indonesian terms in brackets in the agent questions.
   - Suggestion: "use the reader's language, but keep the local terms they will meet in brackets".
10. **Length for a Deep decision is undefined.**
    - The Deep size says "whatever the job needs". `decide` says Deep for health and money.
    - With no ceiling, a health-and-money decision can easily run to 8+ pages, which a non-technical reader will not finish.
    - I aimed for about 3 to 4 printed pages.
    - Suggestion: for decisions, "the recommendation must fit on the first screen; the whole doc ideally under 4 pages".

## Missing at this step
- **No gap-fill step during writing.** The skill only sends researchers for gaps after the critic (Step 5). In practice, gaps show up while writing. The 3-search allowance came from my orchestrator, not from the skill.
- **No instruction to show arithmetic for derived numbers.** The draft includes Class-upgrade cost differences. I put the working in brief.md so the fact-checker can verify them, but the skill does not ask for this.
- **No guidance on dated or "as of" framing when rules change within days.** The OJK deadline is 22 Dec 2026, one week after today. The skill only says to date prices, not to flag imminent rule changes. I flagged it by hand.
- **"Say when a professional should confirm" does not say which professional.** For insurance, the right person is not a doctor or a lawyer. I wrote "a licensed agent, and read the RIPLAY yourself". A short mapping by topic would help.

## What worked
- The "answer first" rule and the "pick B instead if" pattern from `decide` gave the document a clear spine.
- "Mark anything you could not confirm as unconfirmed" made the AXA conflict and the missing premiums easy to handle honestly.
- The quality bar items "the obvious next question a reader would ask is already answered" and "ready to use today" pushed me to add the agent question list and the BPJS check step. These are probably the most useful parts for this reader.
