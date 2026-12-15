# Analysis of quarterly_sales.csv (2026)
Method: python/pandas on the attached file (scripts in ../scripts/analyse.py, analyse2.py). 384 rows, no blanks, no duplicate keys; 96 rows per quarter. IDR bn = IDR 1,000,000,000.
Gross margin (GM) = gross_margin_idr column as given.

## 1. Totals
| Quarter | Revenue IDR bn | QoQ | GM IDR bn | GM % |
|---|---|---|---|---|
| Q1 | 88.09 | - | 8.93 | 10.13 |
| Q2 | 100.85 | +14.5% | 10.07 | 9.99 |
| Q3 | 97.83 | -3.0% | 9.99 | 10.21 |
| Q4 | 102.76 | +5.0% | 10.18 | 9.91 |
| FY | 389.53 | | 39.17 | 10.06 |
H1 188.94 / H2 200.59 (+6.2%). Q4 vs Q1 revenue +16.7%; GM +14.1%.

## 2. One-off: vaccines in Q2
Vaccines revenue Q1 4.93, Q2 13.49, Q3 5.40, Q4 5.62 bn. Q2 carried ~8 bn above the run-rate, in every region and channel (hospital 5.67 vs ~2.2 elsewhere).
Excluding vaccines: 83.16 / 87.36 / 92.43 / 97.14 bn = +5.1%, +5.8%, +5.1% QoQ; steady underlying growth; Q4 vs Q1 +16.8%. Ex-vaccine GM%: 10.37 / 10.59 / 10.45 / 10.14 (falling since Q2).
So the Q3 "dip" (-3.0%) is the vaccines spike falling away, not a slowdown.

## 3. Category mix: generics up, branded flat
| Category | Q1 | Q4 | Q4 vs Q1 | FY GM% |
|---|---|---|---|---|
| Branded Rx | 33.19 | 34.28 | +3.3% | 11.13 |
| Generic Rx | 30.04 | 40.28 | +34.1% | 6.93 |
| OTC | 19.93 | 22.59 | +13.3% | 14.89 |
| Vaccines | 4.93 | 5.62 | +14.0% | 6.05 |
Generic Rx became the largest category (39.2% of Q4 revenue vs 34.1% in Q1). Branded Rx share 37.7% -> 33.4%.
Hospital Branded Rx fell 14.34 -> 13.53 bn (-5.7%), the only large line to shrink.

## 4. Channel: e-pharmacy
E-pharmacy revenue 4.52 / 6.94 / 8.72 / 11.42 bn (2.5x; share of revenue 5.1% -> 11.1%). QoQ +54%, +26%, +31%.
Q1->Q4 revenue growth total +14.68 bn: e-pharmacy +6.90 (47%), pharmacy +3.42, hospital +2.82, clinic +1.54.
E-pharmacy GM% (10.0%) is in line with other channels (9.8-10.2%) on gross margin; cost to serve not in data.
Traditional channels ex vaccines: 78.89 -> 86.38 bn (+9.5% Q1->Q4).

## 5. Gross margin erosion
GM% Q1 10.13 -> Q4 9.91 (-0.22 pp). Decomposition by category:
- Q1->Q4: -0.225 pp, all mix (generic share up; generic GM% 6.8% vs branded 11.3%); rates within categories flat overall.
- Q3->Q4: -0.30 pp: mix -0.07, rate -0.23. Rate drop is OTC: OTC GM% 15.22 (Q3) -> 14.33 (Q4); hospital OTC 15.21 -> 13.83, pharmacy OTC 15.20 -> 14.31; across most regions (Jabodetabek 15.01 -> 13.90, Central & East Java 16.01 -> 14.00). At Q4 OTC revenue, the OTC rate drop cost ~IDR 0.20 bn GM in the quarter.
- Every 1 bn of revenue moving from branded to generic costs ~0.044 bn GM (11.26% - 6.84% in Q4).
- Value of 0.22 pp on Q4 revenue = ~0.23 bn GM per quarter (~0.9 bn a year).

## 6. Regions
| Region | Q1 | Q3 | Q4 | Q4 vs Q3 |
|---|---|---|---|---|
| Jabodetabek | 24.31 | 27.10 | 29.09 | +7.3% |
| Central & East Java | 19.71 | 21.80 | 23.14 | +6.1% |
| West Java | 17.22 | 18.86 | 20.01 | +6.1% |
| Sumatra | 13.49 | 15.04 | 15.78 | +4.9% |
| Kalimantan & Sulawesi | 8.43 | 9.62 | 10.05 | +4.5% |
| Eastern Indonesia | 4.93 | 5.41 | 4.68 | -13.5% |
Eastern Indonesia is the only region down, and the fall is almost all hospital: EI hospital 2.19 -> 1.28 bn (-42%, -0.91 bn); EI pharmacy, clinic flat; EI e-pharmacy up (0.48 -> 0.64). A hospital-account event (lost account, credit hold, payment issue or supply problem), not a market-wide decline. Needs an internal answer.

## 7. Units / price
Revenue per unit is constant all year by category (Rx and vaccines ~IDR 85,000; OTC IDR 22,000), identical for branded and generic. The unit field cannot show price changes; growth is treated as volume/mix. Not used further.

## 8. Q1 2027 baseline (estimate)
Method: ex-vaccine revenue = Q4 ex-vaccine 97.14 bn x (1+g), plus vaccines; GM% applied.
- Low: g = -2% (Q1 seasonally softer: Q1 2026 was the lowest quarter; Ramadan/Lebaran falls in Q1 2027; EI hospital not recovered), vaccines 5.0 -> 95.2 + 5.0 = **100.2 bn**; GM% 9.8 -> 9.8 bn.
- Likely: g = +3%, vaccines 5.4 -> 100.1 + 5.4 = **105.5 bn**; GM% 9.9 -> 10.4 bn.
- High: g = +5% (2026 average QoQ), vaccines 5.6 -> 102.0 + 5.6 = **107.6 bn**; GM% 10.0 -> 10.8 bn.
(Q1 2026 actual: 88.09 bn revenue; so likely = +20% YoY.)

## 9. Size of the actions (estimates, per quarter)
- Restore OTC GM% to 15.0% (its Q1-Q3 average ~15.1%) on ~22.6 bn OTC: +0.15 bn GM/quarter (range 0.10-0.20).
- Recover EI hospital to Q3 level: +0.91 bn revenue, ~+0.09 bn GM/quarter.
- Hold generic-driven mix dilution: each 1 pp of revenue share kept in branded rather than generic ~ +0.045 bn GM/quarter at ~103 bn revenue.

## 10. Hospital credit options (added after review round 1; estimates)
Base: Q4 2026 hospital revenue 40.84 bn/quarter, hospital GM% 9.77% (Q4). No receivables or account-level data available, so sales-at-risk shares are judgement assumptions to be replaced by Finance's account review.
| Option | Sales at risk / quarter | GM at risk / quarter | Cash effect |
|---|---|---|---|
| A. Keep current terms | 0 | 0 | Exposed: +6.8 bn tied up per 15 days of slower payment, +13.6 bn per 30 days |
| B. Tighten for JKN-dependent hospitals with weak payment records (assume 1-3% of hospital sales affected) | 0.4-1.2 bn | 0.04-0.12 bn | Caps growth of overdue balances at the accounts most at risk |
| C. Tighten for all hospitals (assume 5-10% of hospital sales affected) | 2.0-4.1 bn | 0.2-0.4 bn | Protects most cash but gives share to competitors |
Calc: 40.84 x 1% = 0.41; x3% = 1.23; x5% = 2.04; x10% = 4.08; GM at 9.77%: 0.04/0.12/0.20/0.40.
Preferred: B - costs at most ~0.12 bn GM a quarter (about half the margin actions' gain) while targeting the risk.
