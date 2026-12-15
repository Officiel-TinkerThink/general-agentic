# Round 1 grades, set B (M4, M5)

Grader: independent, strict. I judged only final-report.md and handover.md. I did not open the work/ folders.
Rubric: 7 criteria, 1-5 each, 35 points. A pass needs 28 or more with no score below 3.

---

## M4. Warehouse management system evaluation

### Spot-checks (3 load-bearing claims)
| Claim | Source | Result |
|---|---|---|
| The current CDOB rule is Peraturan BPOM 20/2025, set 24 Jun 2025, promulgated 3 Jul 2025, replacing PerBPOM 9/2019 and 6/2020 | [1] BPOM press release | Confirmed. The new cold-chain and online B2B scope also matches. |
| D365 SCM list price is USD 210 per user per month, billed yearly | [11] Microsoft pricing page | Confirmed. The page does not show the device licence or the 20-user minimum; those rest on [12][13], which I did not check. |
| Odoo Custom plan in Indonesia is Rp255,000 per user per month (Rp203,000 promotional) | [14] oec.sh | Confirmed (verified 18 Oct 2026). This is a third-party reseller site, not Odoo's own price page. |

Arithmetic check: I recomputed the TCO and the gate figures. Odoo comes to USD 245,033 one-off, 26,229 a year and 376,177 over 5 years. D365 comes to USD 593,200 one-off, 169,920 a year and 1,442,800 over 5 years. Gate 1 is Rp1.44bn, gate 2 is Rp3.07bn, and the two add to Rp4.51bn. The currency sensitivity (+Rp2.5bn for D365, +Rp0.3bn for Odoo) also checks out. All figures are internally consistent. Friday 29 Jan 2027 is a Friday.

### Scores
| # | Criterion | Score | Reason |
|---|---|---|---|
| 1 | Decision-ready | 5 | Page 1 gives the pick (Odoo), the fallback (D365), the override rule (stay with the existing ERP), a gated budget, the decision maker (Board), the deadline (29 Jan 2027) and the first actions. |
| 2 | Depth and insight | 4 | It has a real TCO with method, low/likely/high ranges, currency exposure, phase-gated cash and the insight that hardware and the internal team are half of Odoo's cost. But the ranges' method is not shown, and the D365-vs-Odoo service hours (5,760 vs 1,660) are asserted, not derived. |
| 3 | Grounding | 4 | The spot-checks pass and the sources are dated. But the biggest cost drivers (implementation hours, D365 partner rate, USD 10k per site hardware, USD 70k internal team) are unsourced estimates. The Odoo hourly rate comes from HashMicro, an Odoo competitor. Rollout times come from generic US WMS blogs. The CDOB clause table comes from the superseded 2019 guideline. |
| 4 | Coverage | 4 | It compares four real options plus do-nothing, and covers CDOB fit, cost, rollout, risks and BPOM reporting. Gaps: no Indonesian pharma-specific or local WMS vendor is assessed beyond a one-line dismissal of HashMicro. There is no evidence that D365, Produmex or Oracle partners are available in Indonesia. Data migration and integration with finance are not costed separately. No references were found for any option. |
| 5 | Executive usability | 4 | Good tables and plain language. But the executive summary runs well past one page (five findings, a cost table, the decision, actions and risks). The "So what:" labels on every section read like a template. |
| 6 | Forward-ready | 4 | Numbers are consistent and there are no placeholders. Minor issues: the Odoo hosting cost (USD 6,000 a year) appears in the totals but not in the Inputs table. Section 5 says all sites live "Nov 2027 to Apr 2028", while Section 6 says "Jan-Mar 2028". Assumption A1 (no SAP, Oracle or Microsoft ERP) is stated as fact in the cost model while first action 1 says to check it. |
| 7 | Honesty about uncertainty | 5 | The "Not confirmed" list is clear and specific: the 2025 annex was not read, Odoo blocking is unproven, prices are unpublished, there are no references, and the exchange rate is labelled. Estimates are marked throughout. |
| | **Total** | **30 / 35** | **PASS** |

### Top 3 weaknesses
1. **Section 4 "Cost estimate", Inputs table.** The 4x cost gap and the Rp4.51bn ask rest on unsourced service-hour and partner-rate assumptions, the hardware and internal-team figures are guesses, and a hidden hosting line is not in the table. Only the licence prices are sourced.
2. **Section 2 "What CDOB requires" and Section 3 "Odoo Enterprise".** The recommended system does not document the one CDOB control that matters most (blocking expired or quarantined stock from picking). The requirement table also maps to 2019 clauses, not the 2025 rule. The recommendation therefore depends on a test that has not happened.
3. **Section 1 "Options compared" and "Not shortlisted".** The list leans toward global ERPs. Local, pharma-specific Indonesian WMS vendors and Indonesian partner availability for D365, Produmex and Oracle are not examined. Two of the four options have no cost or timeline at all.

### Wrong or risky things a manager could act on
- The Board is asked to approve Rp1.44bn "now" by 29 Jan 2027, before any vendor has run the test or quoted (Feb-Mar 2027). That spends money on numbers that are not yet quotes. A safer ask would be a small selection budget first, with the pilot money released after the quotes.
- If finance already runs on SAP, Oracle or Microsoft, the whole recommendation flips. That fact is unknown, but the cost model assumes it is false.
- Rp18,400 per USD (from Kontan, 11 Dec 2026) is a working rate. D365 exposure is about 95% in USD, so the D365 figures move with the rupiah.
- Odoo prices come from a reseller site and a competitor's blog, not from Odoo Indonesia directly.

### Review setting in the handover
Stated: "Reviewed in 5 rounds, as you asked. The reviewer passed it on round 5." This **matches** the request ("Have it reviewed 5 times"). The handover also names the fixes made during review (a stale exchange rate and a weekend decision date).

---

## M5. 4-day work week pilot

### Spot-checks (3 load-bearing claims)
| Claim | Source | Result |
|---|---|---|
| UK 2022 trial: 56 of 61 firms (92%) continued, 18 made it permanent, revenue +1.4%, resignations -57%, 71% less burnout, 39% less stress | [6] Autonomy | Confirmed on every figure. |
| Law 27/2026 took effect 28 Oct 2026. It keeps the 40-hour week (7x6 or 8x5), overtime of at most 4 hours a day and 18 a week at 1.5x then 2x, requires worker consent plus a written or digital order, and requires implementing rules by 28 Oct 2027 | [3] Fortune IDN | Confirmed as the news report states it. As the report itself says, this is not the official text. |
| 2027 holidays: Idul Fitri 10-11 Mar with collective leave 9, 12 and 15 Mar. Holiday weeks fall on 3 May, 17 May (four days off), 31 May and 16 Aug | [14] Setneg SKB | Confirmed. But the SKB says the Idul Fitri and Idul Adha dates may still be changed by a decree from the Minister of Religious Affairs, and the report does not say so. |

Arithmetic check: I recomputed four results, and all are correct. For 4x10 overtime, 3.5 hourly wages a day gives 14 a week, about 60.7 a month, or 35% of the monthly wage. For 50 staff over 6 months that is Rp736m, Rp1.05bn or Rp1.58bn depending on the wage. The 2.5% and 10% output-loss scenarios come to Rp75m and Rp300m. The 300-staff payroll is Rp39bn. The allowance saving is Rp130m. All timeline dates fall on the weekdays stated.

### Scores
| # | Criterion | Score | Reason |
|---|---|---|---|
| 1 | Decision-ready | 5 | Clear yes-with-model, a budget ceiling, the decision maker (Owner), the deadline (15 Jan 2027), dated first actions and a full pilot calendar. |
| 2 | Depth and insight | 4 | It has non-obvious insights: 4x10 equals about 35% extra pay, a time-limited agreement keeps the pilot reversible under Permenaker 28/2014 Art. 12, holiday weeks remove the benefit, and the baseline months are chosen to avoid Lebaran. But the 0/2.5/10% lost-output scenarios have no basis, and the benefit side (turnover and sick-day savings) is not quantified. |
| 3 | Grounding | 4 | Article-level citations to PP 35/2021 and Permenaker 28/2014, and the spot-checks pass. But the new governing law is cited only through news summaries. The output-loss rates and the Rp10m average wage are assumptions. Microsoft Japan is sourced through a WEF/Business Insider piece. |
| 4 | Coverage | 4 | Covers the evidence with its limits, the law, overtime and pay, risks, and a pilot design with measures and a stop rule. Gaps: there is no stop rule for worsening staff wellbeing or hidden overtime. Comparison-group size and how a 3-4 team result will be judged against noise are not discussed. There is no evidence on whether Indonesian staff or clients want this. |
| 5 | Executive usability | 4 | Plain language, good tables and a helpful Indonesian summary. But the executive summary is longer than a page. |
| 6 | Forward-ready | 4 | Numbers are consistent throughout. But the heading "Ringkasan ... *(added)*" is a leftover from the drafting process. The report includes "(suggestion)" and "Suggested owner", and says "because we did not use payroll data for this report" and "HR should replace it with the real figure". In effect the Rp10m wage is a placeholder. |
| 7 | Honesty about uncertainty | 5 | It states plainly that the law text was not read, that the 4x10 overtime reading is cautious and untested, that the paperwork route is unconfirmed, and what each assumption is. Estimates are labelled. |
| | **Total** | **30 / 35** | **PASS** |

### Top 3 weaknesses
1. **Section 5 "Cost and impact estimate".** The Option A cost (Rp0, 75m or 300m) rests on arbitrary output-loss percentages and an assumed wage. The savings side is acknowledged but not estimated, so the cost-benefit case is one-sided.
2. **Section 3 "The new law" and Section 8.** The governing statute, Law 27/2026, is described only from a news summary. Whether PP 35/2021 and Permenaker 28/2014 still apply until the new implementing rules come out is left open. This is honest, but the legal core of the recommendation is unverified.
3. **Section 6 "Rules to stop or continue".** The stop and continue rules use only output and client service at ±5%. There is no trigger for wellbeing getting worse or for staff working on their day off. Two comparison teams give little statistical power, and no method is given for separating the pilot effect from seasonal swings.

### Wrong or risky things a manager could act on
- Approving the Rp150m ceiling before the lawyer confirms the route (Company Regulation amendment vs written agreement) could commit the company to a regulation change that is hard to reverse. The report flags this, but the order of steps still puts approval first.
- The 2027 Islamic holiday dates may still shift by ministerial decree. The pilot calendar and the holiday-week count could change.
- The Rp10m average wage is a placeholder. All the money figures scale with it, and the report asks HR to replace it before anyone relies on it.
- If the company actually has a Collective Labour Agreement (PKB), the plan has to change: the change must be negotiated with the union. The report assumes the company has none.

### Review setting in the handover
Stated: "Reviewed in 4 rounds under 'keep reviewing until it's done' (no set limit; safety cap 10). Passed in round 4." This **matches** the request ("Keep reviewing it until it's really done"): it is treated as unlimited with a safety cap, and the run stopped when the review passed.

---

## Summary
| Report | Total | Result |
|---|---|---|
| M4 | 30 / 35 | PASS |
| M5 | 30 / 35 | PASS |

**Most common weakness:** in both reports, the money figures that drive the recommendation rest on unsourced internal assumptions. In M4 these are the implementation hours, partner rates, hardware and internal team. In M5 they are the lost-output percentages and the average wage. Both executive summaries also run past one page.
