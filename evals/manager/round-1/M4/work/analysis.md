# Analysis: 5-year cost and rollout time (estimates)

Working exchange rate: Rp18,400 per USD (Bank Indonesia JISDOR Rp18,423 on 11 Dec 2026, Kontan). First run used Rp16,900 (superseded). All figures USD unless stated; Rp in billions (bn).
Model: tco_model.py in this folder. 5-year TCO = one-off (implementation services + hardware + internal team/validation) + 5 x annual (licences + hosting + partner support).

## Sizing assumption (A2)
Likely: 24 office users (12 branch warehouse heads/admins + 12 HQ supply chain, QA/APJ, purchasing, finance) and 48 handheld scanners (4 per warehouse). Low: 20 + 36. High: 30 + 72.

## Inputs
| Input | Low | Likely | High | Source / basis |
|---|---|---|---|---|
| Odoo Custom, per user/month | Rp203,000 (promo) | Rp255,000 (list) | Rp255,000 | oec.sh; HashMicro "Harga Odoo" |
| Odoo named users (operators need a user each) | 56 | 72 | 102 | sizing |
| D365 SCM full user / month | USD 210 | 210 | 210 | Microsoft pricing page |
| D365 Operations-Device / month | USD 85 | 85 | 85 | Encore, Feb 2026 |
| D365 full users / devices | 20 / 36 | 24 / 48 | 30 / 72 | sizing (min 20 full users) |
| Odoo services hours (template + 11 sites x per-site) | 600 + 11x40 = 1,040 | 1,000 + 11x60 = 1,660 | 1,600 + 11x100 = 2,700 | estimate |
| Odoo services rate | Rp610,000/h | same | same | Odoo Success Pack (Rp61m / 100 h) |
| D365 services hours | 2,500 + 11x120 = 3,820 | 4,000 + 11x160 = 5,760 | 6,000 + 11x240 = 8,640 | estimate |
| D365 partner rate | USD 50/h | 70/h | 100/h | assumption, no source |
| Hardware for 12 sites (scanners, label printers, Wi-Fi) | 72,000 | 120,000 | 180,000 | assumption: USD 6k/10k/15k per site |
| Internal team backfill + validation (CSV) | 40,000 | 70,000 | 120,000 | assumption |
| Odoo hosting / year | 3,000 | 6,000 | 10,000 | assumption |
| Partner support / year | 15% of services | 15% | 20% | assumption |

## Results at Rp18,400 per USD (re-run in round 4; JISDOR Rp18,423 on 11 Dec 2026)
| | Odoo low | Odoo likely | Odoo high | D365 low | D365 likely | D365 high |
|---|---|---|---|---|---|---|
| Licences / year | 7,414 | 11,974 | 16,963 | 87,120 | 109,440 | 149,040 |
| Services (one-off) | 34,478 | 55,033 | 89,511 | 191,000 | 403,200 | 864,000 |
| One-off total | 146,478 | 245,033 | 389,511 | 303,000 | 593,200 | 1,164,000 |
| Running cost / year | 15,586 | 26,229 | 44,865 | 115,770 | 169,920 | 321,840 |
| 5-year TCO | 224,407 (Rp4.13bn) | 376,177 (Rp6.92bn) | 613,837 (Rp11.29bn) | 881,850 (Rp16.23bn) | 1,442,800 (Rp26.55bn) | 2,773,200 (Rp51.03bn) |

Odoo likely / D365 likely = 26%. Odoo hardware + team share = 190,000 / 376,177 = 50.5%. D365 services share = 403,200 / 1,442,800 = 27.9%.

Gates (Odoo likely): pilot = template services 1,000 h x Rp610,000 = Rp610m = USD 33,152 + hub hardware 10,000 + half team 35,000 = USD 78,152 (Rp1.44bn); rollout = 660 h = USD 21,880 + hardware 110,000 + half team 35,000 = USD 166,880 (Rp3.07bn); one-off USD 245,033 (Rp4.51bn); running USD 26,229/yr (Rp0.48bn).

Currency sensitivity (rupiah 10% weaker, Rp18,400 -> Rp20,240): D365 USD-priced share = all but internal team (1,372,800 of 1,442,800) -> +Rp2.53bn over 5 years (+9.5%). Odoo USD-priced share = hardware 120,000 + hosting 30,000 = 150,000 -> +Rp0.28bn (+4.0%). Team cost treated as rupiah for this test.

(Superseded: first run at Rp16,900 gave Odoo 0.39m / D365 1.44m USD.)

## Rollout time (estimate)
- Selection with scripted CDOB demo: 2-3 months.
- Template design-build-validate + pilot at main hub: Odoo 4-6 months; D365 6-9 months (sources: 6-8 months typical; under 5 months achievable with a standard template).
- Remaining 11 sites in 4 waves (3/3/3/2), one wave every 4-6 weeks: 4-6 months (estimate).
- Contract to 12 sites: Odoo 8-12 months; D365 10-15 months. Decision to all 12 live (selection included): Odoo 10-15 months, D365 12-18 months. If the decision is taken end-January 2027: Odoo all sites ~Nov 2027 to Apr 2028; D365 ~Jan to Jul 2028.
