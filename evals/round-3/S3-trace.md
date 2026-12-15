# S3 trace

- **Skill used:** done-for-you:analyze-data (the CSV plus "which products are slipping / what should we do" matches its description directly; `do` only adds to it).
- **Size:** Standard (the skill's default; it's a data question with an action ask).
- **Compute:** Python (analysis-tool stand-in) on the fixture; key figures re-done in a second pass.
- **Searches:** 5 web searches (BMKG 2025/26 season, BMKG 2026/27 season, antibiotics without a prescription, Hep B / hexavalent vaccine, free Hep B for health workers). 11 page fetches: 6 worked (BMKG Dec 2026 update, CNN Indonesia 2 Dec 2026, Antara Dec 2024, Metro TV hexavalent, Koran Jakarta 2023), and the rest failed (kemkes.go.id x3, jdih PDF, infopublik). No customer data went into any search.
- **Output:** chat answer 206 words; deliverable about 650 words, kept inline (see issue 4). File: S3-files/sales-trend-summary.xlsx, with live formulas, recalculated in LibreOffice and read back to check.
- **Data problems handled:** December is partial (today is 15 Dec) but holds full-size figures, so it was left out of every change and the Dec-inclusive figures are shown separately. Insulin September = 0 was treated as missing. With no prices, products were ranked by units only. Units differ across products, so I didn't add them up.

## Self-review fixes (no sub-agents, one strict pass plus a recheck)
1. Took out a Hep B cause I had drafted: free Hep B for health workers (Nov 2023) is real but too old to explain a Jul–Nov 2026 drop. Kept it out rather than stretch it.
2. Dropped the hexavalent vaccine rollout as a cause. It replaces DPT-HB-Hib, not the single Hep B vaccine, so the link was weak.
3. Rechecked every percentage in the text against the code output (Hep B monthly rates, the Dec-inclusive figures, the steady range +2% to +6%).
4. Added BMKG's region split (the peak in most of Java and Bali is February) so the stock advice fits the most likely common case, a Java-based distributor.
5. Defined ORS, BMKG and cetirizine, and spelled out "purchase order".

## Where the plugin was unclear or led me wrong
1. **Partial last period, unusual case:** the skill assumes a partial month shows up as *small* numbers. Here December is calendar-partial but holds full-size numbers (probably a forecast). The rule "leave a partial last period out" still worked, but the skill gives no help for spotting a period that is in the future or forecast. Suggest adding: "check the dates against today; a period that isn't over yet but has full-size numbers is probably a forecast."
2. **Repetition conflict:** the hand-over asks for "the 2 or 3 things to do next" in chat, and the deliverable asks for "2 to 4 suggested actions". Together with "say each fact once", that forces the same actions to appear twice. I kept short steps in chat and put owner and date in the table, but there is still overlap. Suggest saying the chat lists the steps and the deliverable adds only owner, date and detail.
3. **Owner / by-when rule:** "organisation checklists get an owner and a by when" pushed me to make up owners (sales manager, purchasing, warehouse head) and dates. I think that's reasonable, but they are guesses, and the plugin doesn't say to label them as suggested.
4. **Artifact threshold:** "a Standard deliverable over about 600 words goes in an artifact". At about 650 words (links included) I kept it inline because the chat answer and the deliverable read as one reply. The threshold is fuzzy and counts link text. For analyze-data, which is meant to be a chat answer plus a small table, the rule clashes with "answer in chat".
5. **Research value:** this skill says to research outside facts "when they matter". The useful facts were the rainy-season timing and the antibiotic-prescription push. Vaccine policy searches produced nothing usable. A hint like "use research for seasonality, regulation and market context only; don't hunt for causes you can't tie to the dates" would save searches.
6. **Status rule threshold:** "slipping" isn't defined. I used ≤ −5% from Jul to Nov with a steady monthly decline. The skill could suggest stating the cut-off.
