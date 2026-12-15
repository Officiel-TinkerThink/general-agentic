# Warehouse Management System for 12 Warehouses: Options, Cost and Recommendation

**Date:** 15 December 2026
**Prepared for:** Supply Chain Manager, for decision by the Board of Directors

## Executive summary

**Recommendation.** Choose Odoo Enterprise, implemented by an Indonesian partner, as the warehouse management system (WMS) for all 12 warehouses, with SAP Business One plus the Produmex WMS add-on as the fallback. Approve now only Stage 1 (a fit test and a two-warehouse pilot), up to Rp1.4 miliar; release the budget for the other ten warehouses after the pilot passes.

**Key findings**
- **The rule changed in 2025.** CDOB (Good Distribution Practice for medicines) is now BPOM Regulation No. 20 of 2025, in force since 3 July 2025 [1]. It requires batch and expiry recorded at receipt and on delivery, First Expired First Out (FEFO) picking, tracing of every batch, a tested and validated computer system with an audit trail, and stock records kept at least 5 years [1].
- **Among the international options, cost differs by a factor of four.** Estimated 5-year cost: Odoo Rp5.1 miliar, SAP Business One + Produmex Rp15.3 miliar, Microsoft Dynamics 365 Rp19.9 miliar (likely cases, including 48 scanners). The Indonesian vendor HashMicro is lowest at Rp1.4 miliar, but its figures come only from its own marketing [11].
- **Rollout takes about 12 months** for 12 sites (range 9–15): fit test, design and validation, a two-site pilot, then two waves, finishing January 2028.
- **It can pay for itself.** For every Rp10 miliar of stock in a warehouse, each 1 percentage point cut in expired or damaged write-offs saves Rp100 juta a year. Odoo breaks even at a 0.86-point cut; Dynamics 365 needs 3.32.

**Cost (estimate).** Odoo: first 12 months Rp2.0–3.5 miliar (likely Rp2.55 miliar); 5 years Rp3.9–7.8 miliar. Based on 60 system users, list and published guide prices (not quotes) at Rp18,406 per US dollar [16], and implementation of USD 70,000–150,000.

**Decision needed.** The Board of Directors approves Stage 1, up to Rp1.4 miliar, by Friday 29 January 2027, so the fit test runs February–March 2027.

**First actions**
1. Finance reports the last 12 months' expired and damaged write-offs per warehouse, to fix the payback baseline.
2. Supply Chain Manager and the Responsible Pharmacist (APJ) write ten CDOB test scenarios; Odoo, SAP Business One + Produmex and HashMicro partners run them on sample data.
3. Pick two pilot warehouses with good Wi-Fi close to head office.

**Top risks**
- Odoo's audit trail and quality-release steps are not yet tested against CDOB clauses 3.31–3.35; the fit test settles this before the large spend.
- Prices are list or guide figures, mostly from the US; Indonesian quotes may differ.
- Regulation 20/2025 has no transition period and has applied since 3 July 2025 [1]; how BPOM treats certificates issued under the 2019 rule at the next inspection is not confirmed.

## 1. Options compared

| Option | 5-year cost, likely (range), Rp miliar | Time to all 12 sites | CDOB fit (from vendor documents) |
|---|---|---|---|
| **C. Odoo Enterprise** (recommended) | 5.1 (3.9–7.8) | ~12 months (estimate) | Lots, expiry dates and FEFO removal built in [10]; multi-warehouse [9]; audit trail and quality release to be tested |
| B. SAP Business One + Produmex WMS | 15.3 (8.1–37.7) | ~9–12 months (estimate) | Expiry, FEFO picking, quality status, recall support, audit trail, multi-site [8] |
| A. Microsoft Dynamics 365 Supply Chain Management | 19.9 (14.4–32.0) | ~12–15 months (estimate) | Full tier-1 suite; most configuration needed |
| D. HashMicro (Indonesian vendor) | 1.4 (0.9–2.5) | ~12 months (estimate; vendor publishes none) | Not confirmed; pharma references not seen |

**Considered and dropped:** Oracle WMS Cloud, Manhattan, SAP Extended Warehouse Management and Infor WMS. They publish no list prices, so they could not be costed on the same basis; the Board can add one to the fit test if it wants a tier-1 benchmark.

**Why Odoo wins.** It handles batch, expiry and FEFO in its standard inventory module (the audit trail is the item the fit test must prove) and costs about a third of SAP Business One + Produmex and a quarter of Dynamics 365 over five years, so it pays back on a modest cut in write-offs. **What would change the answer:** if the company already runs SAP Business One for finance, Produmex becomes the natural pick; if Odoo fails the audit-trail or quarantine test, SAP Business One + Produmex is next; if the group runs Microsoft ERP, Dynamics 365 is worth quoting.

## 2. What CDOB requires of the system

**So what:** these clauses are the pass/fail test for any vendor. Shared spreadsheets are hard to validate and do not log who changed or deleted a record, which clauses 3.31–3.35 require.

BPOM Regulation No. 20 of 2025 on the CDOB Standard was set on 24 June 2025 and promulgated on 3 July 2025 [1][2]. It revokes Regulation No. 9 of 2019 and its 2020 amendment (Article 8) and applies from the date of promulgation (Article 9) [1]. New in this version: online business-to-business distribution systems are in scope, and cold-chain products have detailed rules [2].

| CDOB requirement | Annex clause [1] | What the WMS must do |
|---|---|---|
| Batch number and expiry recorded at receipt | 5.44 | Capture batch and expiry on every receipt, by scan |
| Batch and expiry on delivery documents | 5.81(d) | Print them on every delivery note |
| FEFO storage and picking | 5.55, 5.76 | Direct pickers to the earliest-expiring batch |
| Trace each batch's distribution; recall records and reconciliation | 5.84, 6.40, 6.46 | Show which customers got which batch and quantity; reconcile distributed vs returned in a recall |
| Risk-based stock counts; differences investigated | 5.59–5.60 | Cycle counts with variance records |
| Computer system tested before use; validated by the user | 3.31–3.32 | Vendor supplies test scripts; company signs off |
| Audit trail of changes and deletions | 3.35 | Log who changed what, when |
| Off-site backup, kept not less than 5 years | 3.38 | Cloud or second-site backup |
| Stock movement traceable for at least 5 years | 4.24(b) | 5+ years of history online |
| Temperature at least 3 times a day; cold chain monitored continuously by data logger | 3.21 | Link or store logger data per storage zone |

**BPOM reporting.** Distributors must report receipts and distribution of medicines monthly by the 25th of the following month, and narcotics, psychotropics, precursors and certain misuse-prone drugs by the 10th (BPOM Regulation No. 2 of 2022 as amended by No. 14 of 2023, in force 20 October 2023) [3]. The WMS should produce these reports directly. BPOM Regulation No. 33 of 2018 governs 2D barcodes on medicine packs [4]; any shortlisted WMS should be able to scan them at receipt, so the company is ready if scanning duties extend to distributors.

## 3. The real options

**So what:** there are two credible price levels. Odoo and local vendors cost under Rp1 miliar a year to run; SAP Business One and Dynamics 365 cost Rp2.6–2.8 miliar a year in subscriptions alone (likely case).

- **Microsoft Dynamics 365 Supply Chain Management** lists at USD 210 per user per month, paid yearly (USD 300 for Premium) [5]. A US partner guide puts implementation at USD 60,000 to over USD 500,000, with multi-site work toward the top, and 6–9 months for a mid-size company [6].
- **SAP Business One with Produmex WMS.** SAP publishes no list price; a 2026 price guide gives USD 95–250 per user per month in the cloud, or USD 3,500–5,500 per named user one-time plus about 18% a year maintenance, with implementation of USD 15,000–150,000 over 3–6 months [7]. Produmex is a life-sciences WMS add-on that handles expiry dates, FEFO picking, quality status, recall support, forward and backward tracing, temperature-zone picking, multiple warehouses and an audit trail [8]. Its price is not published.
- **Odoo Enterprise** costs about USD 24.90 (Standard) or USD 37.40 (Custom) per user per month, billed yearly; hosting on Odoo.sh runs USD 150–500 a month for 30–200 users; a 50-user multi-warehouse implementation costs USD 60,000–120,000 [9]. The estimates below use the higher Custom price. Its inventory module supports lot tracking, expiration dates and FEFO removal by nearest removal date [10].
- **HashMicro** (Indonesian) lists its ERP from Rp5 juta a month for mid-size and larger firms [12]. Its own market guide puts enterprise WMS at Rp5–10 juta a month, or Rp150–500 juta for a custom build [11]. These are marketing figures, not quotes, and its pharmaceutical-distributor references are not confirmed.

## 4. Cost estimate

**So what:** at a likely Rp5.1 miliar over five years, Odoo is the cheapest option with documented batch, expiry and FEFO features, and it pays back on write-off savings alone in the likely case. HashMicro would too, if its fit and prices are confirmed.

**Method.** Five years of subscription or licence, plus one-time implementation, plus 48 handheld scanners. US dollar prices converted at Rp18,406 (opening rate, 11 December 2026) [16].

**Inputs**
- System users: 60 likely (48 low, 96 high), about 5 per warehouse.
- Scanners: 48 (4 per warehouse) at Rp10.25 juta each = Rp492 juta, same for all options [17].
- Implementation, likely (low–high): Dynamics 365 USD 300,000 (150,000–500,000) [6]; SAP Business One + Produmex USD 100,000 (60,000–150,000) [7]; Odoo USD 100,000 (70,000–150,000), raised from the 50-user guide range for 12 sites and BPOM reports [9]; HashMicro Rp300 juta (150–500 juta) [11].
- Produmex add-on: 30% on top of the SAP Business One user price (no published price).

**Results (estimates, Rp miliar)**

| Option | First 12 months, likely (range) | 5-year total, likely (range) | Per warehouse per year, likely |
|---|---|---|---|
| Odoo Enterprise | 2.55 (1.97–3.51) | 5.14 (3.93–7.77) | 0.09 |
| SAP Business One + Produmex | 3.19 (2.14–4.69) | 15.25 (8.14–37.71) | 0.25 |
| Dynamics 365 SCM | 6.94 (4.18–10.62) | 19.93 (14.38–31.96) | 0.33 |
| HashMicro | 0.89 (0.69–1.24) | 1.39 (0.94–2.49) | 0.02 |

First-12-month figures follow the plan in section 6 (February 2027–January 2028): licences ramp from 10 users (April 2027) to 30 (October) and 60 (December), and the full implementation fee and all scanners fall in this period. The 5-year totals count all 60 licences for all five years, so they are slightly conservative.

**Stage 1 (the amount to approve now).** Fit test to pilot gate, February–September 2027: 60% of the implementation fee (design, build, validation and pilot, a typical milestone split), licences for 10 users for six months, six months of hosting and 8 scanners for the two pilot sites (Rp82 juta). Odoo: likely Rp1.26 miliar (Rp0.91–1.84 miliar). SAP Business One + Produmex: likely Rp1.40 miliar. A ceiling of Rp1.4 miliar covers the recommended option and the fallback in the likely case.

**Savings.** After a WMS goes live, inventory accuracy improves by 20% on average and 46% of companies see higher accuracy within a year [14]. In the US, unsaleable medicines were about 2.9% of volume in 2024 [15], a yardstick for how large expiry and damage losses can be. For every Rp10 miliar of stock in a warehouse, each 1-point cut in write-offs saves Rp100 juta a year. A cut of 0.5 / 1.0 / 1.5 points would save Rp0.6 / 1.2 / 1.8 miliar a year across 12 warehouses. Odoo's average yearly cost over five years is Rp1.03 miliar, so it pays back in the likely case; SAP Business One + Produmex (Rp3.05 miliar a year) and Dynamics 365 (Rp3.99 miliar) do not on write-offs alone. Fewer CDOB inspection findings, faster recalls and less counting labour add value not counted here.

**Scope of the implementation figures:** they assume one integration to the existing finance or accounting system. Replacing the finance system at the same time would add scope and cost.

**What moves the answer most:** the number of users (licence cost scales with it; at 96 users SAP Business One + Produmex reaches Rp37.7 miliar) and implementation scope.

## 5. Rollout time

**So what:** plan on a year to reach all 12 warehouses; the pilot is the gate for the main budget.

Benchmarks: Dynamics 365 mid-size projects take 6–9 months [6]; SAP Business One 3–6 months for the core [7]; a 200-user multi-phase Odoo project 10–14 months [9]. A documented multi-site Oracle WMS rollout started with a 3-warehouse pilot near head office, then added waves of up to 10 warehouses a month; Wi-Fi readiness limited wave size and several rounds of training were needed [13].

**Method for the estimates in the options table:** core implementation benchmark, plus a two-month pilot, plus about four months for two waves. Dynamics 365: 6–9 months core, so 12–15 months to all sites. SAP Business One: 3–6 months core, so 9–12 months. Odoo and HashMicro: about 12 months on the plan in section 6 (Odoo's 200-user benchmark is 10–14 months [9]; HashMicro publishes none).

## 6. Implementation plan

| Phase and timing | What | Owner | Cost, Odoo likely |
|---|---|---|---|
| 0. Fit test, Feb–Mar 2027 | Ten CDOB scenarios run by 3 vendor partners on sample data; partners' PBF references checked; one chosen | Supply Chain Manager, APJ, IT head | Internal time |
| 1. Design and validation, Apr–Jul 2027 | Configure, build BPOM reports, test scripts, user validation (CDOB 3.31–3.32), master-data cleanup | Partner, QA, IT | Stage 1: Rp1.26 miliar for phases 1–2 |
| 2. Pilot, Aug–Sep 2027 | 2 warehouses live, one-month parallel run, stock accuracy check | Warehouse heads, partner | (in Stage 1) |
| Gate, early Oct 2027 | Board releases the rest if the pilot passes validation and the accuracy target | Board of Directors | — |
| 3. Wave 1, Oct–Nov 2027 | 4 warehouses | Partner, regional managers | Rest of implementation fee, scanners and licences: about Rp3.9 miliar over 5 years |
| 4. Wave 2, Dec 2027–Jan 2028 | 6 warehouses | Partner, regional managers | (in the above) |

## 7. Risks and how to handle them

| Risk | Likelihood | Impact | Response |
|---|---|---|---|
| Chosen system lacks a CDOB-grade audit trail or quarantine release | Medium | High | Make both pass/fail items in the fit test; fall back to SAP Business One + Produmex |
| Quotes exceed estimates | Medium | Medium | Ask all vendors for 5-year cost on the same user count |
| Poor master data (batches, locations) at go-live | High | High | Count and clean stock before each go-live |
| Wi-Fi gaps in warehouses | Medium | Medium | Site survey before choosing waves [13] |
| Staff resistance | Medium | Medium | Train in waves; super-user per warehouse |
| Next BPOM inspection applies the 2025 rule while warehouses still run on spreadsheets | Medium | High | APJ confirms BPOM's approach for existing certificates; document current controls until go-live |

## 8. Assumptions and not confirmed

| Assumption | Value | Basis | Effect if wrong |
|---|---|---|---|
| System users | 60 (48–96) | 5 per warehouse | Licence cost moves 1:1; Odoo stays the cheapest international option in every case |
| Exchange rate | Rp18,406/USD | 11 Dec 2026 [16] | ±10% rate moves USD-priced options ±10% |
| Produmex add-on price | +30% on SAP user price | No published price | Each 10 points moves the SAP 5-year total by about Rp1.0 miliar |
| Odoo implementation | USD 100,000 (70,000–150,000) | US guide for 50 users [9] | −Rp0.55 to +Rp0.92 miliar on the 5-year total |
| Stock per warehouse for break-even | Rp10 miliar | Unit of calculation | Break-even scales directly |
| Implementation paid by pilot gate | 60% | Typical milestone split | Moves only the Stage 1 amount, by about Rp0.2 miliar per 10 points |
| Licence ramp | 10 → 30 → 60 users | Plan in section 6 | First-12-month figure only |
| Existing finance system | Separate from the WMS; integration needed | Not given | If SAP Business One already runs, prefer Produmex |

**Not confirmed:** Indonesian prices for all four options (settle with quotes in the fit test); Odoo's audit trail against CDOB 3.35 (settle in the fit test); how BPOM treats CDOB certificates issued under the 2019 rule (APJ to confirm with BPOM); the exact data fields of the BPOM monthly report (Annex III of Regulation 2/2022); whether 2D-barcode scanning duties apply to distributors (APJ to confirm with BPOM); HashMicro's pharmaceutical references; current write-off rate per warehouse (Finance to report).

## Sources
1. Peraturan BPOM No. 20 Tahun 2025 tentang Standar Cara Distribusi Obat yang Baik, official text, BPK JDIH, 3 Jul 2025. https://peraturan.bpk.go.id/Download/388087/peraturan-bpom-no-20-tahun-2025.pdf
2. BPOM, "BPOM Tetapkan Peraturan Terbaru tentang Standar CDOB", press release, 8 Aug 2025. https://www.pom.go.id/siaran-pers/bpom-tetapkan-peraturan-terbaru-tentang-standar-cara-distribusi-obat-yang-baik
3. Peraturan BPOM No. 14 Tahun 2023 (amending No. 2 Tahun 2022) on reporting by pharmaceutical industry and PBF, official text, 20 Jul 2023. https://peraturan.go.id/files/peraturan-bpom-no-14-tahun-2023.pdf
4. BPOM, "Percepatan Penerapan System 2D Barcode", 4 Jul 2019. https://www.pom.go.id/berita/percepatan-penerapan-system-2d-barcode
5. Microsoft, Dynamics 365 Supply Chain Management pricing, read Oct 2026. https://www.microsoft.com/en-us/dynamics-365/products/supply-chain-management/pricing
6. Dynamics Square USA, "Dynamics 365 Supply Chain Implementation Cost in USA (2026 Guide)", ERP Software Blog, 6 Mar 2026. https://erpsoftwareblog.com/2026/03/dynamics-365-supply-chain-implementation-cost/
7. ERP Research, SAP Business One pricing 2026. https://erpresearch.com/pricing/sap-business-one
8. Boyum Solutions, Produmex WMS for Life Sciences, brochure v02.2020. https://www.boyum-solutions.com/wp-content/uploads/2025/09/produmex_wms_for_life_sciences_en.pdf
9. Octura Solutions, "How Much Does Odoo Cost per Month? 2026 Guide", 18 Apr 2026. https://octurasolutions.com/resources/how-much-does-odoo-cost-per-month-2026.md
10. Odoo, Odoo 17 documentation, FEFO removal. https://www.odoo.com/documentation/17.0/applications/inventory_and_mrp/inventory/warehouses_storage/removal_strategies/fefo.html
11. HashMicro, "Harga Aplikasi Gudang WMS 2026", 16 Jul 2026, updated 7 Oct 2026. https://www.hashmicro.com/id/blog/harga-aplikasi-gudang-wms/
12. HashMicro, "Harga Sistem ERP di Indonesia 2026", 16 Nov 2026. https://www.hashmicro.com/id/blog/harga-sistem-erp-indonesia/
13. Jade Global, "Implementing WMS for 30+ Warehouses in 12 Months", COLLABORATE 18, 2018. https://www.slideshare.net/slideshow/collaborate-18-presentation-implementing-wms-for-30-warehouses-in-12-months/97325737
14. Nucleus Research, "WMS improves inventory accuracy by 20 percent", 7 Dec 2023. https://nucleusresearch.com/?p=37829
15. Inmar, "What the Latest Data Shows About Unsaleable Returns", 11 Mar 2026. https://www.inmar.com/blog/insights/healthcare/latest-data-shows-about-unsaleable-returns
16. Bisnis.com, "Rupiah Dibuka Melemah ke Rp18.406 per Dolar AS", 11 Dec 2026. https://market.bisnis.com/read/20261211/93/2028714/rupiah-dibuka-melemah-ke-rp18406-per-dolar-as-hari-ini-1112
17. Barcode Store Solutions, Zebra TC22 listing, Tokopedia, read 1 Dec 2026. https://www.tokopedia.com/barcode-store-solutions/zebra-tc22-mobile-computer-pdt-pda-android-scanner-barcode-2d-handheld-touchscreen-nfc-1730860483413510125


---
CHAT HANDOVER:

**Recommendation:** Go with Odoo Enterprise, rolled out by an Indonesian partner, across all 12 warehouses. If Odoo fails the CDOB test, SAP Business One with the Produmex WMS add-on is the fallback. For now, approve only Stage 1: a fit test and a two-warehouse pilot.

**The 3 numbers that matter**
- **Rp5.1 miliar:** Odoo's likely 5-year cost (range Rp3.9–7.8 miliar). SAP Business One + Produmex is about Rp15.3 miliar and Dynamics 365 about Rp19.9 miliar.
- **Up to Rp1.4 miliar:** Stage 1, from February to September 2027.
- **About 12 months:** time to get all 12 warehouses live, finishing January 2028.

**Decision needed:** the Board of Directors approves Stage 1 (up to Rp1.4 miliar) by Friday 29 January 2027, so the fit test can run February–March 2027. Money for the other ten warehouses is released only if the pilot passes, at a gate in early October 2027.

**Not confirmed**
- Indonesian prices. All figures are list or guide prices, not quotes; the fit test should bring quotes.
- Whether Odoo's audit trail meets CDOB clause 3.35. The fit test is a pass/fail check on this.
- How BPOM treats CDOB certificates issued under the 2019 rule. The 2025 regulation has no transition period.
- The exact data fields BPOM's monthly report requires.
- Whether 2D-barcode scanning duties apply to distributors.
- HashMicro's pharmaceutical references.
- Your current write-off rate per warehouse. Finance should report it, as it sets the payback baseline.

**Files:** WMS-Recommendation-12-Warehouses.docx (Word) and final-report.md (the same report in Markdown).

Reviewed in up to 5 rounds, as you asked ("reviewed 5 times"). All 5 ran, and the report passed both the critic and the reviewer on round 5. Next time, say "review it 3 times" or "keep reviewing until it's done" to change this.
