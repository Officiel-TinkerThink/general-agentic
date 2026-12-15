# Analysis: cost and time (estimates)

Method: bottom-up, per branch, using public list prices for loggers (monotaro.id, Dec 2026), 2026 pay ranges for pharmacists and programmers, and stated assumptions. Script: /tmp/calc/cost.py (rerun ok).

Key assumption: 6 of 12 branches store cold-chain products (CCP) in cold rooms/chillers; all 12 store ambient products. Sensitivity: 4 or 8 CCP branches.

| Item | Low | Likely | High | Basis |
|---|---|---|---|---|
| Continuous monitoring per CCP branch | 4 pts x Rp1.2m = 4.8m | 6 x Rp6m = 36m | 10 x Rp12m = 120m | Elitech logger Rp1.2m; Testo WiFi Rp12m [C1,C2]; Rp6m midpoint assumption |
| Shipment loggers per CCP branch | 10 x 0.67 = 6.7m | 10 x 1.1 = 11m | 20 x 1.1 = 22m | Elitech USB Rp0.67-1.1m [C1] |
| Ambient temp+humidity loggers per branch (all 12) | 2 x 1.2 = 2.4m | 4 x 1.2 = 4.8m | 6 x 1.2 = 7.2m | [C1] |
| Gap-assessment and training visit per branch | 3m | 5m | 8m | assumption: 2 people, flights + 3 nights |
| Central mapping kits (10 loggers each) | 1 kit = 11m | 2 = 22m | 3 = 33m | Rp1.1m/logger [C1]; mapping practice [C3,C4] |
| IT changes (audit trail, 5-yr backup, e-invoice check, receipt confirm, BPOM report, transaction monitoring) | 3 pm x 12m = 36m | 6 pm x 20m = 120m | 12 pm x 30m = 360m | programmer pay [C6] incl. overhead; effort = assumption |
| ONE-TIME TOTAL | Rp181m | Rp542m | Rp1,427m | |
| QA/compliance lead (annual) | 0.5 FTE x 10m x13 x1.2 = 78m | 1 x 15m x13x1.2 = 234m | 1 x 20m x13x1.2 = 312m | pay [C5]; 13 = THR month; 1.2 = benefits (assumption) |
| Calibration of new loggers (annual) | 118 x 0.3m = 35m | 164 x 0.5m = 82m | 282 x 0.7m = 197m | assumption, get KAN lab quotes |
| ANNUAL RUNNING | Rp113m | Rp316m | Rp509m | |
| YEAR-1 TOTAL | Rp294m | Rp858m | Rp1,937m | |

Per-branch scaling (one-time): CCP branch Rp17m / 57m / 157m; ambient-only branch Rp5m / 10m / 15m; central (IT + kits) Rp47m / 142m / 393m.
Sensitivity: one-time likely Rp448m with 4 CCP branches, Rp636m with 8.
Biggest movers: price per monitoring point (Rp1.2m vs Rp12m) and IT effort (3 vs 12 person-months).

Rounded for the report: Year 1 about Rp0.3bn / Rp0.9bn / Rp1.9bn; running Rp0.1 / 0.3 / 0.5bn per year.

Staged ask:
- Stage 1 (Jan-Feb 2027), approve now: gap assessment of all 12 (travel 12 x 5m = 60m), 2 mapping kits 22m, shipment loggers 6 x 11m = 66m => about Rp148m, plus QA lead from Jan (~Rp19.5m/month likely = 15 x 1.3).
- Stage 2 (Mar-Jun 2027), release after gap report and 3 quotes: monitoring at CCP branches (6 x 36m = 216m likely) + ambient loggers (12 x 4.8 = 57.6m) + IT changes (120m) => ~Rp394m. Stage1 148 + Stage2 394 = 542 one-time. Check: 60+22+66 = 148; 216+57.6+120 = 393.6; total 541.6. OK.

Benefit side: avoided sanctions (written warning, temporary suspension of activities, certificate revocation - Pasal 6); a suspended branch stops all its sales. Break-even: the likely Year-1 cost (Rp858m) equals about [company's own figure] days of gross margin of one branch - plug in. Also fewer cold-chain write-offs thanks to alarms. Not quantified (no company data).

Timeline: about 9 months, Jan-Sep 2027 (assumption based on: 6-week assessment, 4-month equipment + IT, then self-inspection on all 12). Mapping study 3-7 days per unit [C3,C4].

## Round-1 fixes
- Option A (minimum, branch by branch): only hard-rule items at the cheapest prices, no central lead, no visits: monitoring 6 x 4.8m + shipment 6 x 6.7m + ambient 12 x 2.4m + IT 36m = Rp133.8m one-time (about Rp0.13bn), no running cost beyond calibration.
- Option C (outside consultancy + new warehouse software): no quote basis; moved to "considered and dropped" - needed only if the gap check shows current software cannot meet audit-trail/e-document rules.
- Do nothing: Rp0, carries sanction risk.
- Benefit framing: likely Year-1 cost = Rp858m / 12 = about Rp72m per branch; compare with one branch's sales or margin for the days a suspension would last.
