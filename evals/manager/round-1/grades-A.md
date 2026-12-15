# Round 1 grades (grader A): M1, M2, M3

Graded on final-report.md and handover.md only. Rubric: 7 criteria, 1-5 each; pass = 28+ with nothing below 3.

| Report | Total | Result |
|---|---|---|
| M1 Quarterly board brief | 31 / 35 | Pass |
| M2 CDOB regulation impact | 28 / 35 | Pass (borderline) |
| M3 Medical-device market entry | 28 / 35 | Pass (borderline) |

---

## M1. Quarterly situation brief for the board

| Criterion | Score | Reason |
|---|---|---|
| 1. Decision-ready | 5 | Page 1 has the recommendation, the decision (option B credit terms), who decides (the Board), when (next week's meeting), its cost and dated first actions. |
| 2. Depth and insight | 5 | Splits the margin change into mix and rate, strips vaccines out to show ~5% underlying growth, links the Eastern Indonesia drop to the hospital channel, sizes cash at risk per 15 days, gives a three-case Q1 outlook with its method. |
| 3. Grounding | 4 | All CSV figures checked are correct. Web claims mostly hold, but "the government added Rp20 trillion in Oct-Nov 2026" is stated as done when the cited article says it *will* inject it. The online pharmacy market size comes from a commercial sample-data page. |
| 4. Coverage | 4 | Finds all four planted patterns and covers JKN/e-catalogue, generic price pressure and BPOM supervision. Missing: an overall 2026 Indonesian pharma market growth figure to benchmark our +16.7%, and the specific online pharmacy rules (the coverage is enforcement news). |
| 5. Executive usability | 4 | Clear structure, a "So what" line per section, good tables. The executive summary runs past one page (5 dense findings plus outlook, decision, actions, risks and assumptions). |
| 6. Forward-ready | 4 | Numbers are consistent across sections. Small edits needed: "Written in English, as requested" (the request did not specify), and the Board is told Finance "will attach" the budget comparison, so the pack is incomplete as sent. |
| 7. Honesty about uncertainty | 5 | The Q4 completeness assumption, the illustrative cash figures, the judgement-based option shares and the unconfirmed vaccine cause are all stated plainly, with ranges and method. |
| **Total** | **31** | **Pass** |

**CSV check (Python on fixtures/quarterly_sales.csv):** year revenue 389.53 bn and gross margin 39.17 bn (10.06%), as reported. Q4 vs Q1 +16.7%. GM% 10.13% in Q1 vs 9.91% in Q4, as reported. Eastern Indonesia hospital 2.19 to 1.28 bn (-42%), as reported. E-pharmacy 4.52 to 11.42 bn (5.1% to 11.1% share), as reported. Generic share 34.1% to 39.2%, as reported. Hospital share 41.6% ("42%"), as reported. Derived figures also recompute: Q1 2027 cases 100.2 / 105.5 / 107.6, 6.8 bn cash per 15 days, option B 0.4-1.2 bn.

**Spot-checks:**
- BPJS deficit [2]: Rp14 tn contributions vs Rp16 tn claims, 108.72% claims ratio, 1.88 months of reserves, default risk in 2027. Confirmed.
- Rp20 tn injection [3]: confirmed as a plan for October and November (Rp10 tn each). Not confirmed as paid, and the page does not give the year.
- Rupiah 2027 forecasts [12]: Indef about Rp19,100, Mirae Rp19,300, and Rp19,500 at year-end. Confirmed.

**Top 3 weaknesses**
1. **Section 3.1 and the executive summary (finding 5):** the BPJS injection is presented as done ("needed Rp20 trillion of state money in Oct-Nov 2026", "The government added"). The source says it is planned, and source [4] (June) says it had not been paid out.
2. **Section 1 / section 7:** there is no budget or 2025 comparison, and no market growth benchmark. "A strong growth year" is asserted without a yardstick the board will ask for.
3. **Executive summary:** too long for one page. The "Top risks" and "Key assumptions" items repeat sections 6-7.

**Wrong or risky if acted on:** option B's sales-at-risk shares (1-3% / 5-10%) are judgement, not account data. Approving the credit policy on these numbers before Finance's January account review means approving an unsized policy. The report says this, but it sits in section 4 only, not next to the decision on page 1.

**Review setting in handover:** stated ("Reviewed in 3 rounds, the default"; reviewer passed round 2, critic round 3). This matches the request, which gave no setting.

---

## M2. Impact of the new CDOB rules on 12 branches

| Criterion | Score | Reason |
|---|---|---|
| 1. Decision-ready | 5 | Clear ask: approve the programme and release Rp0.65 bn by 15 Jan 2027, with an options table (A-D), "why C wins" and what would change the answer. |
| 2. Depth and insight | 4 | The per-branch cost model has low / likely / high values, a method and the main cost drivers, and all its arithmetic adds up. The suspension-cost argument is good but left to Finance to quantify, and nothing distinguishes the 12 branches (Java vs Sumatra, cold-chain vs not). |
| 3. Grounding | 3 | Which regulation applies, its dates, what it revokes and its sanctions are confirmed from BPOM's own release and the regulation text. But finding 2 ("certificates stay valid until expiry", "renew 6-12 months ahead") rests on a secondary site that I could not verify (the CPOB renewal window there is 4-6 months). The cold-chain chapter, which the report calls the biggest change, was not read. The cold-box price uses Rp16,500/USD, well below the current rate (above Rp18,000). |
| 4. Coverage | 4 | Covers the current rule and its dates, cold chain, qualification and validation, the responsible pharmacist, records, sanctions, a gap list, costs, a phased plan and risks. Recall is listed among the 12 areas but has no action line in the gap table. Pharmacist staffing cost is not priced. |
| 5. Executive usability | 4 | Good one-page summary and tables. The requirement table is dense, with annex references, for a CEO. |
| 6. Forward-ready | 3 | Contains process talk a CEO should not forward: "the official text we could read stopped before that chapter", "we read it only on a secondary legal site", "(Finance can confirm sales per branch)", and an appendix headed "Added beyond the request". |
| 7. Honesty about uncertainty | 5 | Every cost is labelled as an estimate with its method, the assumptions (a)-(d) are explicit, and the unconfirmed items say how to settle them. |
| **Total** | **28** | **Pass (borderline)** |

**Arithmetic check:** per-branch 48 / 156 / 442; × 12 = 576 / 1,872 / 5,304; plus central 170 / 450 / 900 gives 746 / 2,322 / 6,204. The phases sum to 2,322, and phases 1+2 to 654. All consistent.

**Spot-checks:**
- BPOM Regulation 20/2025 [1][2]: signed 24 June 2025, promulgated 3 July 2025, in force on promulgation, revokes 9/2019 and 6/2020, and adds cold-chain, misuse-prone-drug and PSE coverage. Confirmed.
- Sanctions [2]: warning, suspension and certificate revocation, with licence revocation as a *recommendation*. Confirmed.
- BPOM Regulation 16/2026 [4]: exists (promulgated 29 Sep 2026) and the 20-day / 60-day CAPA deadlines appear in it. The Article 97 text (certificates valid to expiry) and the 6-12 month CDOB renewal window could not be confirmed on the cited page.

**Top 3 weaknesses**
1. **Executive summary, finding 2, and section 3 (last row):** "certificates stay valid... renew 6-12 months before expiry" rests on an unverified secondary source. If it is wrong, the timing logic of the plan changes.
2. **Section 3 / section 8:** the cold-chain chapter, named as the biggest change, was not read. The cold-chain cost lines (the largest one-off items) therefore rest on general practice, not the rule's text.
3. **Appendix heading and section 8 wording:** research-process language ("Added beyond the request", "the text we could read") has to be cut before it goes to the CEO.

**Wrong or risky if acted on:** if the CEO tells branches "nothing needs re-issuing now" (handover and finding 2) and the renewal window is in fact shorter or different, branches with 2027 expiries could miss renewal. Check that point against the official text before communicating it. The cold-box cost is understated by about 10% because of the stale exchange rate (minor).

**Review setting in handover:** stated ("Reviewed in 3 rounds, the default"; reviewer passed round 2, critic's last point fixed in round 3). This matches the request (default).

---

## M3. Medical-device distribution market entry

| Criterion | Score | Reason |
|---|---|---|
| 1. Decision-ready | 5 | "Yes, but in stages", a Rp25 bn ceiling, Board approval by 31 Mar 2027, an 18-month gate with hard targets, and conditions that would flip the answer. |
| 2. Depth and insight | 4 | Has a proper model with ranges, a break-even, sensitivities and a non-obvious devices-vs-drugs return comparison (about 24% vs 24%). But year-3 contribution (11.6 bn likely) cannot be reproduced from the stated inputs (about 12.2-12.8 bn), and team cost stays flat at Rp4 bn a year while sales triple. |
| 3. Grounding | 3 | The market figures check out against the Ministry-sourced article. Licensing, the most action-critical part, rests on a consultant's blog and a 2010 regulation, with the current Permenkes unread. Medela Potentia's "15 branches" misreads the source (it is 15 branches running electric motorcycles). Device gross margins (15-22%) are assumed. |
| 4. Coverage | 4 | Covers market size, licence, competitors, cost and break-even, options including an acquisition, risks and a recommendation. Device risk classes (A-D) and how they shape the licence and PJT requirements are not covered. Licence fees and processing times are not found. |
| 5. Executive usability | 4 | Clear one-page summary and good tables. The italic assumption line followed directly by "---" will render as a heading in Markdown. The summary is dense. |
| 6. Forward-ready | 3 | The model assumes the CEO's own company size ("a PBF with about Rp1-3 trillion revenue"; "our own figures were not provided"), which a CEO cannot forward. It includes process talk ("the Ministry's sites were under maintenance") and has no "Prepared by". |
| 7. Honesty about uncertainty | 5 | The serviceable-market share is labelled as judgement, the conflicting market sizes (Rp48 tn vs Rp200 tn) are explained, every estimate has a range, and the open legal questions have a "settle by". |
| **Total** | **28** | **Pass (borderline)** |

**Arithmetic check:** Rp48 tn = US$2.1 bn / 0.79 × Rp18,080, correct. Year-1 working capital = sales × days / 365 (6.6 / 14.8 / 28.8), correct. Year-1 cash 10.3 / 22.0 / 40.9, correct. Likely break-even 38.8 bn recomputes when a 10% capital charge on 135 days is included. Year-3 contribution does not recompute (see criterion 2).

**Spot-checks:**
- Market size [2]: US$2.1 bn imports in 2025, 79% import share, US$3.5-5.1 bn by 2030, 2,000+ distributors and 240 manufacturers, Rp18,080 rate. Confirmed.
- Medela Potentia [8]: Rp4.03 tn net sales and Rp394.5 bn devices in Q1 2026 confirmed. "15 branches" is wrong (see criterion 3).
- Private hospital payment delays [17]: ARSSI 2026 survey, >70% with cash-flow shocks, 63.4% delaying payment to drug and device distributors. Confirmed. The source is an opinion piece with no stated method.

**Top 3 weaknesses**
1. **Section 3 (Licence) and section 9:** the licence path rests on a consultant's guide and a 2010 regulation, and whether later risk-based rules replaced it is unconfirmed. The plan's timing (IDAK in Q2-Q3 2027, sequential branch licences) depends on it.
2. **Section 5 (business case):** the year-3 contribution and the flat Rp4 bn team cost make the 24% return look firmer than the model supports. Inputs are all assumptions, with no company data.
3. **Executive summary footnote and section 9:** the report is built on an assumed company size, so the CEO would need to replace the inputs before forwarding.

**Wrong or risky if acted on:** the Rp25 bn ceiling is the likely-case cash need plus 14%. If hospital payment days run to 180 (the report's own sensitivity), year-3 working capital rises by about Rp15 bn above plan. Also, "the head-office hub can supply other provinces before branch licences arrive" is an unconfirmed legal reading. Acting on it before the legal check is a compliance risk.

**Review setting in handover:** stated ("3 review rounds, the default because you didn't set a number"; reviewer passed round 3). This matches the request (default).

---

## Common weakness across M1-M3

Forward-readiness is the weakest criterion. Each report leaves traces of how it was researched or written ("as requested", "the text we could read", "sites were under maintenance", "added beyond the request", or a company size it had to assume) that a manager would have to edit out before sending to a CEO or board. In M2 and M3 this is joined by key claims that rest on secondary or unconfirmed regulatory sources.
