# Analysis: 5-year cost per option, rollout time, break-even

(All "M" figures in the model output = Rp miliar. Exchange rate Rp18,406/USD, Bisnis.com 11 Dec 2026 [FX]. Model: analysis-model.py; output: analysis-model-output.txt.)

## Common assumptions
| Input | Low / Likely / High | Basis |
|---|---|---|
| Licensed system users | 48 / 60 / 96 (4 / 5 / 8 per warehouse) | Assumption for a 12-site PBF: head, 2 inventory admins, QA/APJ delegate, receiving lead per site; scanner logins shared where licence allows. Licence cost scales 1:1 with users. |
| Handheld scanners | 48 (4 per warehouse) x Rp10.25 juta = Rp492 juta, same for all options | Zebra TC22 price, Tokopedia official store, 1 Dec 2026 |
| Horizon | 5 years | Typical software evaluation horizon |
| Excluded | Internal staff time, Wi-Fi upgrades, label printers, partner support after go-live, tax | Same for all options or not yet known |

## Option inputs
| Option | Subscription | Implementation (low / likely / high) | Basis |
|---|---|---|---|
| A. Microsoft Dynamics 365 SCM | USD 210/user/month list | USD 150k / 300k / 500k | Microsoft price page; US partner guide USD 60k-500k+, multi-site toward higher end, 6-9 months |
| B. SAP Business One + Produmex WMS | USD 95 / 150 / 250 per user/month, plus 30% allowance for Produmex add-on | USD 60k / 100k / 150k | ERP Research B1 cloud USD 95-250, impl USD 15k-150k, 3-6 months; Produmex price not published (allowance is an assumption) |
| C. Odoo Enterprise (Custom) | USD 37.40/user/month + Odoo.sh hosting USD 150 / 300 / 500 per month | USD 70k / 100k / 150k | Octura 2026 guide: USD 60k-120k for 50 users incl. multi-warehouse; raised for 12 sites and CDOB reports |
| D. HashMicro (Indonesian) | Rp5 / 10 / 25 juta per month | Rp150 / 300 / 500 juta | HashMicro's own 2026 blog: enterprise WMS Rp5-10 juta/month, custom Rp150-500 juta; high case scaled up for 12 sites (assumption) |

## Results (Rp miliar)
| Option | Year-1 cash, likely (range) | 5-year total, likely (range) | Per warehouse per year, likely |
|---|---|---|---|
| A. D365 SCM | 8.80 (5.48-14.15) | 19.93 (14.38-31.96) | 0.33 |
| B. SAP B1 + Produmex | 4.92 (2.91-10.14) | 15.25 (8.14-37.71) | 0.25 |
| C. Odoo Enterprise | 2.89 (2.21-4.16) | 5.14 (3.93-7.77) | 0.09 (Rp86 juta) |
| D. HashMicro | 0.91 (0.70-1.29) | 1.39 (0.94-2.49) | 0.02 (Rp23 juta) |
Check: C likely = 60 x 37.40 x 12 + 300 x 12 = USD 30,528/yr = Rp0.56 M; x5 = 2.81; + impl USD100k = 1.84; + scanners 0.49 => 5.14. OK.
Check: A likely = 60 x 210 x 12 = USD151,200 = Rp2.78 M/yr; x5 = 13.92 + 5.52 + 0.49 = 19.93. OK.

## Savings side (break-even)
- Yardsticks: average inventory accuracy +20% after WMS; 46% of firms improve accuracy within a year (Nucleus, Dec 2023). US unsaleable pharma returns ~2.9% of volume in 2024 (Inmar, Mar 2026) - a yardstick for how large expiry/damage losses can be, not the company's rate.
- Scalable rule: for every Rp10 miliar of stock in a warehouse, each 1 percentage point cut in expired/damaged write-off saves Rp100 juta a year.
- Break-even (likely case, if a warehouse holds Rp10 miliar of stock): Odoo needs a 0.86-point cut; SAP B1+Produmex 2.54; D365 3.32; HashMicro 0.23.
- Illustrative gain (assumption): write-off cut of 0.5 / 1.0 / 1.5 points on Rp10 miliar per warehouse = Rp50 / 100 / 150 juta per warehouse per year = Rp0.6 / 1.2 / 1.8 miliar for 12 warehouses. Odoo's likely average annual cost over 5 years = Rp1.03 miliar -> pays back in the likely case; D365 (Rp3.99 miliar/yr average) and SAP B1 (Rp3.05 miliar/yr) do not on write-offs alone.
- Not quantified: avoided CDOB findings / certificate risk, faster recalls, labour in stock counts, fewer wrong-batch deliveries.

## Rollout time (12 sites)
Benchmarks: D365 mid-size 6-9 months; SAP B1 3-6 months (core); Odoo 200-user multi-phase 10-14 months; Oracle WMS case: 3-site pilot then waves up to 10 sites/month, Wi-Fi readiness limited waves.
Likely plan for any option: selection 2 months + design/build/validation 4 months + 2-site pilot 2 months + 2 waves (4 then 6 sites) 4 months = about 12 months (low 9, high 15). D365 and custom builds sit at the high end.

## Pick
Odoo Enterprise via an Indonesian implementation partner: covers the CDOB must-haves natively (lots, expiry, FEFO removal, multi-warehouse), costs about a third of SAP B1+Produmex and a quarter of D365 over 5 years, and pays back on a modest write-off cut. SAP B1 + Produmex is the runner-up (stronger documented life-sciences WMS: quality status, recall, audit trail) and becomes the pick if the company already runs SAP B1 or if Odoo fails the audit-trail/quarantine test. HashMicro is cheapest but its CDOB fit and figures are from its own marketing; keep it in the fit test only if it shows pharma references. D365 only if the group already runs Microsoft ERP.
Staged ask: approve now only the fit test (scripted CDOB demo with 2-3 vendors, Jan-Feb 2027) and the 2-site pilot; release the wave budget after the pilot passes validation and a stock-accuracy target.

## Round-1 fixes: Board ask and ramped first-year cash (analysis-stage.py)
- Plan dates: fit test Feb-Mar 2027; design/validation Apr-Jul; pilot (2 sites) Aug-Sep; gate early Oct; wave 1 (4 sites) Oct-Nov; wave 2 (6 sites) Dec 2027-Jan 2028 = 12 months.
- Licence ramp (assumption): 10 users Apr-Sep 2027 (core team, then pilot sites), 30 users from Oct 2027, 60 from Dec 2027 -> 240 user-months in the first 12 months (vs 720 at full count).
- Implementation paid 60% by the pilot gate (design, build, validation, pilot), 40% across the waves (assumption: typical milestone split; no published benchmark).
- Stage 1 (fit test to pilot gate) = 60% implementation + 60 user-months + 6 months hosting + 8 pilot scanners (Rp82 juta).
| Option | Stage 1, likely (range), Rp miliar | First 12 months, ramped, likely (range) |
|---|---|---|
| Odoo | 1.26 (0.91-1.84) | 2.55 (1.97-3.51) |
| SAP B1 + Produmex | 1.40 (0.88-2.10) | 3.19 (2.14-4.69) |
| D365 | 3.63 (1.97-5.84) | 6.94 (4.18-10.62) |
| HashMicro | 0.32 (0.20-0.53) | 0.89 (0.69-1.24) |
- Board ask: Stage 1 ceiling Rp1.4 miliar = Odoo likely Rp1.26 miliar with room for the SAP fallback's likely Rp1.40 miliar.
- 5-year totals left at full licence count all five years (conservative; slight overstatement of year 1).
- Rollout method: core benchmark + 2-month pilot + 4 months of waves. D365 6-9 core -> 12-15 months; SAP B1 3-6 core -> 9-12; Odoo plan 12 (benchmark 10-14 for 200 users); HashMicro ~12 (not published; same plan assumed).
