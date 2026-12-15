# Analysis (lead), 15 Dec 2026. Scripts run in Python; totals checked.

## 1. Market size
- 2025 apparent consumption US$2.78 bn (ITA) ; Kemenkes: imports US$2.1 bn = ~79% of need -> implied US$2.66 bn. Range US$2.66-2.78 bn.
- At Rp18,080/US$ (rate used by Katadata, Jul 2026): Rp48.1-50.3 tn. Report as "about Rp48-50 tn".
- Growth to Kemenkes 2030 projection US$3.5-5.1 bn from US$2.78 bn: 4.7%-12.9% a year (CAGR over 5 years).
- Target sanity: 12 branches x Rp10 bn = Rp120 bn = ~0.24% of a Rp50 tn market.

## 2. Unit economics per branch (estimate) - steady state (year 2)
Inputs (basis):
| Input | Low | Likely | High | Basis |
|---|---|---|---|---|
| Device revenue per branch, Rp bn/yr | 5 | 10 | 20 | assumption; 0.1-0.5% market share across 12 branches |
| Gross margin | 12% | 15% | 20% | floor: Enseval blended 10.0% (9M 2025); ceiling: OneMed 34.8% is a manufacturer margin |
| Days sales outstanding (DSO) | 150 | 120 | 90 | assumption; 63.4% of hospitals delayed paying distributors (ARSSI 2026) |
| Days inventory (DIO) | 90 | 75 | 60 | assumption, typical wholesale stock cover |
| Days payable to principals (DPO) | 60 | 60 | 60 | assumption |
| Branch PJT | Rp9 m/month x13 | | | midpoint of PBF pharmacist Rp6-12 m (kantorku 2026); 13th month = THR |
| 2 product specialists per branch | Rp12 m/month x13 each | | | assumption, top of PBF pharmacist range |
| Extra handling & delivery | 3% of revenue | | | assumption; shares existing drug routes |
| Financing cost of working capital | 9% a year | | | assumption, typical working-capital loan rate |
Head office (annual): national PJT Rp15 m/month (midpoint senior Rp10-20 m), business-unit head Rp30 m/month (assumption), QA/regulatory officer Rp10 m/month (assumption); x13 = Rp0.715 bn/yr.
One-off: legal/KBLI Rp0.025 bn (proxy izin.co.id Rp4.9-9.5 m deed/NIB, plus margin); training Rp0.05 bn; ERP/traceability changes Rp0.2/0.35/0.5 bn (assumption); CDAKB warehouse fit-out per site Rp0.05/0.10/0.15 bn (assumption: segregated area, temperature/humidity logging, racking, SOPs).

Per branch, likely: revenue 10; gross profit 1.5; branch opex 0.73; COGS 8.5; working capital 8.5 x 135/365 = 3.14; financing 0.28; branch contribution 0.49 before head-office share 0.06.

## 3. Results (Rp bn) - year 1 at 50% of steady revenue, year 2 steady
| Scenario | Pilot (3 branches) Y2 revenue | Pilot Y2 contribution after HQ cost | Full (12) Y2 revenue | Full Y2 contribution | Full working capital | Full one-off | Return on capital, full (Y2 contrib / (one-off + WC)) |
|---|---|---|---|---|---|---|---|
| Low | 15 | -1.24 | 60 | -2.81 | 26.0 | 2.38 | negative |
| Likely | 30 | 0.75 | 120 | 5.14 | 37.7 | 1.63 | 13% |
| High | 60 | 7.13 | 240 | 30.68 | 47.3 | 0.88 | 64% |
Full-roll-out contribution margin: low -4.7%, likely 4.3%, high 12.8% (Enseval operating margin yardstick 3.2%).

Pilot money at risk (not recoverable) in first 12 months of selling: one-off + year-1 loss = low 1.02+1.62 = Rp2.6 bn; likely 0.73+0.63 = Rp1.4 bn; high 0.43 (year 1 profitable). Working capital tied up in pilot year 1: Rp3.3 / 4.7 / 5.9 bn (recoverable by running down stock and collecting receivables, less bad debts).

## 4. What moves the answer most
- Gross margin: each 1 point on Rp120 bn = Rp1.2 bn a year.
- DSO: 30 fewer days on COGS ~Rp102 bn = ~Rp8.4 bn less working capital (~Rp0.75 bn/yr less financing at 9%).
- Revenue per branch: below about Rp5.3 bn per branch a year the line does not cover its own and head-office costs at a 15% margin (break-even below).

Break-even revenue per branch (full roll-out, steady state): solve n*(r*gm - pjt - spec - 0.03r - r*(1-gm)*135/365*0.09) = HQ.
 per branch fixed 0.429; variable margin = 0.15 - 0.03 - 0.85*0.37*0.09 = 0.15-0.03-0.0283 = 0.0917; HQ per branch = 0.715/12 = 0.0596; r = (0.429+0.0596)/0.0917 = Rp5.3 bn per branch per year (likely-margin case).
