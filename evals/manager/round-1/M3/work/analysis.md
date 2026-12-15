# Analysis (lead's own calculations; model in /tmp/m3calc/model.py, reproduced below)

## 1. Market sizing
- Official base: 2025 device imports US$2.1 bn = ~79% of national needs (Kemenkes, Jul 2026) -> implied 2025 need = 2.1/0.79 = US$2.66 bn ~= Rp48 tn at Rp18,080/US$ (the rate Katadata used).
- Cross-check: trade.gov 2025 est. market US$2.78 bn (close). Kemenkes 2030 projection US$3.5-5.1 bn = Rp63-92 tn.
- Minister's Rp200 tn is a much broader definition (not used as base; shown as upper bound).
- Addressable for a PBF-style distributor (consumables, BMHP, IVD/rapid tests, simple and home-care devices; excluding capital equipment, implants, radiology): ESTIMATE 30-50% of the market -> Rp14 / 19 / 24 tn (low/likely/high). Method: judgement; Pure Global shows surgical (US$1.36 bn of 3.28 bn imports, 41%) and radiology (US$0.56 bn, 17%) are the largest import segments and are mostly specialist/capital lines, leaving roughly 40% for the rest.

## 2. Scenarios (ESTIMATES; Rp billion)
Inputs (low / likely / high):
- Licensing, CDAKB set-up, consultants, SOPs: 0.3 / 0.6 / 1.0
- Warehouse adaptation (segregated device zones, real-time temperature & humidity monitoring) at 3 / 4 / 6 hub branches, 0.30 / 0.50 / 0.60 each
- IT (lot/serial tracking in ERP): 0.3 / 0.6 / 1.0
- Team: 10 / 18 / 28 heads (PJT + product specialists + sales + 1-2 technicians), fully loaded Rp180 / 200 / 220 million per head per year
- Fixed running cost = team + Rp0.4 bn (licence upkeep, audits, calibration contracts)
- Gross margin 15% / 18% / 22% (assumption: above pharma ~10% [EPMT]; device distributor IRRA net margin 5.96% vs EPMT 2.5%)
- Variable distribution cost 4% / 4% / 4.5% of sales (uses existing fleet and warehouses)
- Net working capital days (receivables + inventory - payables) 120 / 135 / 150 (assumption; hospitals pay slowly: 63.4% of private hospitals delayed distributor payments, ARSSI 2026)
- Cost of capital 10%
- Sales year 1: 20 / 40 / 70; year 3: 60 / 120 / 200

Results:
| | Low | Likely | High |
|---|---|---|---|
| One-off set-up | 1.5 | 3.2 | 5.6 |
| Fixed running cost / year | 2.2 | 4.0 | 6.6 |
| Working capital, end yr 1 | 6.6 | 14.8 | 28.8 |
| Cash needed in year 1 (one-off + fixed + WC) | 10.3 | 22.0 | 40.9 |
| Margin per Rp of sales after distribution cost and capital charge | 7.7% | 10.3% | 13.4% |
| Break-even annual sales | 28.5 | 38.8 | 49.0 |
| Operating contribution yr 1 | 0.0 | 1.6 | 5.7 |
| Working capital, yr 3 | 19.7 | 44.4 | 82.2 |
| Operating contribution yr 3 (fixed cost +30%) | 3.7 | 11.6 | 26.5 |
| Yr 3 after 10% capital charge on WC | 1.8 | 7.2 | 18.3 |
- Year-3 likely sales Rp120 bn = 0.6% of likely addressable market (Rp19 tn); 0.25% of total market (Rp48 tn).
- Scale check: Medela Potentia device sales Rp394.5 bn in Q1 2026 alone (~Rp1.6 tn annualised, ~9.8% of its sales); IRRA ~Rp1.1 tn in 2025. Year-3 likely target is ~1/10 of IRRA.
- Capital tied up by yr 3 (likely): one-off 3.2 + WC 44.4 = Rp47.6 bn; operating contribution 11.6 -> ~24% pre-capital-charge return on capital employed (ESTIMATE).

## 3. Which assumption moves it most
1. Working-capital days: likely case at 180 days instead of 135 -> WC yr 3 = 120*180/365 = 59.2 (+14.8); capital charge rises 1.5; break-even sales = 4.0/(0.14-0.049) = 44.1.
2. Gross margin: 15% instead of 18% -> break-even = 4.0/(0.11-0.037)=54.8; yr 3 contribution 120*0.11-5.2 = 8.0.
3. Sales ramp: depends on winning 3-5 principals; without principals there are no products to sell.

## 4. Options
A. Stay drugs-only: no cost; forgo a market growing ~4%/yr (Minister) to Rp63-92 tn by 2030 (Kemenkes); competitors (KFTD, Medela Potentia) already bundle devices with drugs for the same hospitals.
B. Staged entry (recommended): one IDAK, CDAKB at 4 hub warehouses, consumables/IVD/simple devices from 3-5 principals sold to existing customers; gate at month 18. Cash yr 1 ~Rp22 bn (likely), range 10-41.
C. Full-line national entry incl. capital equipment and large tenders: needs engineers, after-sales workshops, tender teams; competes with specialists (Esa Medika: own factories, 200+ hospitals); cash need above the high case (not modelled).
D. Buy a small licensed device distributor: faster licence and principals; price unknown (no data found).

## 5. Added after review round 1
### 5a. Devices vs putting the money into drugs (ESTIMATE; /tmp/m3calc/compare.py)
- Drugs: gross margin ~10% [EPMT], distribution 4% -> 6% per Rp of sales; working capital 90 days (assumption) -> 3.5% after 10% capital charge; return on working capital 24.3% before capital charge. Rp22 bn of extra drug working capital would carry ~Rp89 bn of extra drug sales and ~Rp5.4 bn contribution - IF that much extra drug demand can be won without cutting price.
- Devices (likely): 14% per Rp of sales before fixed cost, 10.3% after capital charge; year-3 return on capital employed 24.4% (low 17.5%, high 30.2%).
- Conclusion: per rupiah of capital, devices in the likely case earn about the same as drugs (24% vs 24%); per rupiah of sales, devices earn ~2.3x (14% vs 6%). The case for devices is new demand from existing customers and defending hospital accounts against one-stop competitors, not a higher return on capital. Low case is worse than drugs.
### 5b. Budget ceiling
- Ceiling Rp25 bn = likely year-1 cash Rp22.0 bn + ~14% contingency. The high case (Rp40.9 bn) only occurs if year-1 sales reach ~Rp70 bn; the extra working capital (up to Rp41 bn) to be released only if the sales run-rate passes Rp50 bn and working-capital days stay <= 135. "Year 1" = first 12 months after the first hub starts selling.
### 5c. Branch licences
- Each hub outside the head-office licence needs its own branch device licence from its provincial health office, after the head-office IDAK is issued; so hubs open in sequence. Licence line (0.3/0.6/1.0) is taken to cover head office plus 2/3/5 branch hubs; no source gives fees.
