# S3 trace: "Which products are slipping and what should we do?" (sales.csv)

## Skill chosen and why
**analyze-data.** The request is a shared table plus a business question about trends and bottom items. That matches the skill's description almost word for word ("shares sales figures ... asks ... find trends, top or bottom items"), and its examples are close ("find the customers who ordered less this quarter"). `do` also matches loosely ("figure out"), but analyze-data is more specific and would win. I read analyze-data/SKILL.md, then the `do` skill's references/deliverables.md (Spreadsheet analysis shape), references/quality-bar.md (for the self-review), references/effort-levels.md (for sizing), and do/SKILL.md itself, because analyze-data says "The method (same as the `do` skill)".

## Size chosen
**Standard.** That's the skill's default, and the ask fits: one table, a recommendation, about 1 to 2 pages. No "quick" or "deep" signal from the user.

## Brief (in my head)
- **Who it's for:** a non-technical manager at a pharma distributor in Indonesia who will act on it (chase accounts, adjust stock).
- **What done looks like:** the slipping products named with numbers, a prioritized action list, data problems, and a summary spreadsheet.
- **Assumptions:** the figures are units sold, and December is treated as given (flagged).

## What I computed (python3 -I, scripts in /tmp/s3work, fixture untouched; md5 checked before and after)
- 12 rows. No duplicates, no blanks, no total rows. Units differ by product (box, tube, vial, bottle, pack). No prices or revenue.
- Per product: Jul→Dec change in units and %, Jul→Nov %, average of Oct–Dec vs average of Jul–Sep, least-squares slope as % of mean per month, and count of consecutive monthly declines ending in Dec.
- **Slipping (5 straight monthly declines):**
  - Vitamin C: −36.1%, −2,200 tubes
  - Amoxicillin: −27.2%, −785 boxes
  - Hepatitis B vaccine: −24.4%, −190 vials
  - Ibuprofen: −12.9%, −270 boxes
  - All four were already down by November: −28.7%, −21.1%, −17.9%, −10.0%.
- **Growing:**
  - ORS: +81.1%
  - Cough syrup: +43.0%
  - Cetirizine: +33.5%
- **Steady:** Paracetamol, Metformin, Amlodipine, Omeprazole, Insulin.
- **Ibuprofen + Paracetamol combined:** 6,220 / 6,290 / 6,060 / 6,250 / 6,270 / 6,290. Flat, so this is likely substitution.
- **Insulin:** Sep = 0, excluded from averages. Treated as a stock-out or missing entry.
- **Deliverable:** S3-files/sales-trend-summary.xlsx (Summary + Notes sheets), built with openpyxl using values, not formulas (avoids the "preview shows 0" problem). Read back after saving to verify.
- **Web research (no user data in queries):** 3 searches, 4 fetches.
  - BMKG Dec 2026 rainy-season update: peak in Dec 2026 for 47.0% of area.
  - WHO dengue fact sheet: paracetamol yes, avoid ibuprofen/NSAIDs.
  - detikHealth on BPOM, 3 Nov 2026: 80% of antibiotic use is without a prescription, and distributors face sanctions for breaking the rules.
  - Antara, Dec 2024 (Menkes appeal): read but not used, too old to explain a 2026 trend.

## Questions I would have asked
None. The skill says to ask only if a wrong guess would ruin the result. The two real unknowns are covered by stated assumptions and flags, not questions:
- Is December partial or a forecast?
- What happened with the Sep insulin zero?

If asking had been warranted, the best single question would have been: "Are the December numbers actual sales to date, or a forecast? (Default: treat as a full month.)"

## What the self-review caught (one strict fresh-reader pass against quality-bar.md; no sub-agents)
- **Ibuprofen was nearly listed as a plain "slipper."** Checking the analgesic category total showed a flat combined figure, so it was reframed as a likely shift, with low priority and a "don't overstock" action. Without this the manager might have started a recovery push on a product that isn't really losing.
- **December partial-month risk.** Today is 15 Dec, but Dec values follow the trend smoothly (none halved), so they're likely forecast or full-month. I verified the conclusion holds on Jul→Nov alone and said so, instead of hedging the whole answer.
- **Removed an unsupported speculation** (government immunization program crowding out private Hep B vaccine sales). I had no source, so I limited it to checkable actions: lost accounts, tenders, failed deliveries.
- **Dropped the 2024 Menkes article** as evidence for a 2026 trend. Kept the Nov 2026 BPOM item and worded it carefully, because the article mentions no new pharmacy crackdown. The draft says "may be", with "unconfirmed" in the handover.
- **Checked every number in the reply** against the script output:
  - % changes
  - 2,200 tubes
  - 6,220 → 6,290 boxes
  - the 700 → 640 → 590 acceleration
  - "rising every month" for cetirizine (true)
  - "rising since September" for cough syrup (Aug dipped, so "every month" would have been wrong)
- **Added the "protect growing products from running out" point.** The question was "what should we do", and the obvious follow-up from a distribution manager is the stock side, not just the decliners.
- **Language:** user wrote in English, so the reply is in English. Jargon removed: "QoQ" → "last three months vs first three", "slope" not mentioned.

## Where the skill instructions were unclear, contradictory or unhelpful
1. **allowed-tools contradicts the body.** analyze-data's frontmatter lists only Read, Glob, Grep, but the body says "When you can run code (Cowork, Claude Code), calculate with code", and the method step 2 says "research yourself with web search". In a runtime that enforces allowed-tools strictly, the skill couldn't compute or search as instructed. It should add Bash (or omit allowed-tools) and WebSearch/WebFetch. The `do` skill has the same gap for Bash/Write: it says to save files but lists no write tool.
2. **"If facts matter, research" is ambiguous for data questions.** For "what's in my data", the facts are in the file, so research could look out of scope. For "what should we do", outside context (season, regulation) made the recommendations much better. The skill should say: research context only to explain causes or shape actions, and never put user data in queries. The privacy line is there and was useful.
3. **The deliverable shape has no "what to do" slot.** The Spreadsheet analysis shape (answer, table, method, data problems, file) has no place for recommended actions. Here the user explicitly asked "what should we do", which is half the question. I added a prioritized action section. The shape should include "What to do about it (when asked or obvious)".
4. **No guidance on partial periods or unit mixes.** The data-check list covers blanks, duplicates, totals rows, text in number columns and outliers. It misses three common traps that mattered here:
   - the current month may be incomplete or a forecast (date of the data vs today)
   - units differ across rows, so totals across products are meaningless
   - volume vs value: no prices means there's no money ranking
   These are worth adding.
5. **The review step is heavy for this size.** "Fact-checker re-does the key calculations from the data", without sub-agents, means re-running my own script, which is weak independent checking. A concrete instruction would make the self-review stronger: "recompute the headline numbers a second, different way (e.g., by hand for 2 rows)". I did spot checks by hand.
6. **Saving location is vague.** "Save ... in the person's folder", but the skill doesn't say where in Cowork, or whether to save the file when the answer is already complete in chat. It's minor, and I followed the test's path.
7. **Handover order vs "answer first".** `do` Step 6 says "The result itself (or, if saved as a file, its name and a 2 to 4 line summary)". That could be read as replacing the in-chat answer with a file pointer. For data analysis the in-chat answer is the product, and the file is secondary. analyze-data should say that explicitly. A literal reading might hand a manager "see the xlsx" instead of the answer.
8. **"Sources on every important fact"** sat a bit awkwardly with figures from the user's own file. I treated "from your file" as implicit for all table figures and linked only the external facts. The skill could say so.
