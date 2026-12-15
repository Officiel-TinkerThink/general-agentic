# Choosing a Warehouse Management System for Our 12 Warehouses

**Date:** 15 December 2026
**Prepared for:** Board of Directors, via the Supply Chain Manager

---

## Executive summary

**Recommendation.** Replace the warehouse spreadsheets with **Odoo Enterprise (Custom plan), implemented by an experienced Indonesian Odoo partner**, rolled out first at the main hub and then to the other 11 warehouses in four waves. Sign only after Odoo passes a two-day scripted CDOB (Cara Distribusi Obat yang Baik, Indonesia's Good Distribution Practice) test on our own products; if it fails, go with **Microsoft Dynamics 365 Supply Chain Management (D365)**. If we already run SAP, Oracle or Microsoft as our main business system, use that vendor's warehouse module instead.

**Key findings**
1. **The rules changed in 2025.** BPOM's CDOB standard is now Peraturan BPOM No. 20 Tahun 2025, set on 24 June 2025, which replaces the 2019 guideline [1]. It requires batch number and expiry date to be recorded at receipt and on delivery documents, First-Expired-First-Out (FEFO) picking, locked quarantine, immediate recall and, where records are computerised, a validated, access-controlled, backed-up system [1][3]. CDOB does not require a warehouse system as such, but spreadsheets give no access control, no enforced FEFO and slow recalls, which is hard to defend in a BPOM inspection.
2. **There are four real options** for a distributor our size: Odoo, D365, SAP Business One with the Produmex pharma warehouse add-on, and Oracle Warehouse Management Cloud. All handle batch, expiry and FEFO [9][10][21][22]. D365 is documented to block a batch from reservation, picking and shipping out of the box [21]; Produmex lists quality-status management [10]; Odoo documents expiry alerts but not blocking [9].
3. **Odoo costs about a quarter of D365.** Estimated 5-year total cost of ownership: Odoo **Rp6.9 billion (USD 0.38 million)** likely, D365 **Rp26.6 billion (USD 1.44 million)** likely. Odoo is priced in rupiah in Indonesia, while D365's published prices are in US dollars, so a weaker rupiah widens the gap.
4. **Rollout takes about a year.** From decision to all 12 warehouses live: Odoo 10–15 months, D365 12–18 months (estimate).
5. **We must also report to BPOM.** Every PBF and branch must report its receipts and distribution of medicines to BPOM online: quarterly for specified medicines and active ingredients, and monthly for narcotics, psychotropics, precursors and certain commonly misused medicines [4]. The system should produce these reports directly.

**Cost (estimates, 5 years, all 12 sites)**

| | Low | Likely | High |
|---|---|---|---|
| Odoo | Rp4.1bn (USD 0.22m) | Rp6.9bn (USD 0.38m) | Rp11.3bn (USD 0.61m) |
| D365 | Rp16.2bn (USD 0.88m) | Rp26.6bn (USD 1.44m) | Rp51.0bn (USD 2.77m) |

Likely case: 24 office users, 48 handheld scanners, Rp18,400 per USD [23]; method in section 4.

**Decision needed.** The Board to approve, by **Friday 29 January 2027**, a project budget of about **Rp4.51 billion (USD 245,000) one-off plus Rp0.48 billion (USD 26,000) a year**, released in two gates: **Rp1.44 billion** now for selection and the main-hub pilot, and **Rp3.07 billion** for the other 11 warehouses once the pilot passes (about September 2027).

**First actions**
1. Confirm what system finance runs today (this decides whether the stay-with-your-ERP rule applies).
2. Write the CDOB test script and invite two Odoo partners, one D365 partner and one SAP Business One + Produmex partner to run it and quote (February–March 2027); ask each for two Indonesian pharma-distributor references.
3. Name a project lead and the Apoteker Penanggung Jawab (responsible pharmacist) as validation owner.

**Top risks**
- Odoo does not document blocking expired stock from picking; this must be shown in the test or built and validated.
- Poor product and batch master data or weak training, which would make the new system as unreliable as the spreadsheets.
- Implementation cost overrun, especially if we ask for heavy customisation.

---

## 1. Options compared

| Option | Fit for us | 5-year cost (estimate) | To all 12 sites |
|---|---|---|---|
| **Odoo Enterprise** via Indonesian partner | Good: lot/expiry, FEFO, alerts documented; blocking of expired stock must be configured; lowest cost; priced in rupiah | Rp4.1–11.3bn (likely Rp6.9bn) | 10–15 months |
| **Dynamics 365 SCM** | Strong: batch expiry, FEFO, batch blocking, sellable days per customer; higher cost; priced in USD | Rp16.2–51.0bn (likely Rp26.6bn) | 12–18 months |
| **SAP Business One + Produmex WMS** | Most pharma-specific: batch/expiry, FEFO, recall, quality status, audit trail, temperature zones | Prices not published; quote needed | Not estimated |
| **Oracle WMS Cloud** | Fits if we already use Oracle; standalone WMS beside an existing ERP | List price per user unclear (USD 75 or 550/month, min 20 users); quote needed | Not estimated |
| **Stay on spreadsheets** | No FEFO enforcement, access control or fast recall; weak position in a CDOB inspection | No software cost; manual effort and expiry losses not measured | n/a |

**Why Odoo wins.** On the information available, Odoo covers the CDOB checklist at roughly a quarter of the D365 cost and can be live sooner. D365 is stronger on batch blocking out of the box, which is why it is the fallback and why blocking is a pass/fail item in the test. The big Indonesian distributors run tier-one systems (according to the third-party database Apps Run The World, Enseval and Anugrah Argon Medica use Oracle E-Business Suite and the Kimia Farma group uses SAP S/4HANA) [6][7][8], but they are many times our size. For a company moving from spreadsheets, a lighter system proven in a pilot is the lower-risk path. Staying on spreadsheets saves software cost but leaves FEFO, quarantine and recall dependent on manual discipline, and CDOB sanctions run up to revocation of the CDOB certificate [5].

**What would change the answer.** (a) If our finance already runs on SAP, Oracle or Microsoft, stay with that vendor. (b) If Odoo fails the CDOB test, choose D365. (c) SAP Business One + Produmex is invited to the test because it is built for life-sciences warehousing; if its quote comes back within about 1.5 times the Odoo price and it passes the test, it should win.

---

## 2. What CDOB requires of the system

**So what:** The checklist below is what every vendor must demonstrate on our own data before we sign.

The current standard is Peraturan BPOM No. 20 Tahun 2025 on CDOB, set by the Head of BPOM on 24 June 2025 and promulgated on 3 July 2025. It replaces Peraturan BPOM No. 9 Tahun 2019 and its 2020 amendment, adds online and business-to-business distribution, and has more detailed cold-chain rules [1]. It is aligned with the international PIC/S and WHO good distribution practice guides [5]. Article 4 allows PBFs to apply CDOB through an electronic system, run in-house or by a licensed provider, and the provider must itself apply CDOB [2]. Reported sanctions run from written warnings to revocation of the CDOB certificate [5].

The detailed technical requirements below come from the 2019 guideline that the 2025 standard replaces [3]; clause numbers may have changed.

| Requirement | 2019 clause | What the WMS must do |
|---|---|---|
| Batch and expiry at receipt | 4.15 | Force batch and expiry entry or scan at goods receipt |
| Batch and expiry on delivery papers | 4.41, 9.11 | Print them on every delivery note and invoice |
| FEFO, with enough remaining shelf life | 4.24, 4.36 | Direct picking to the earliest-expiring usable batch |
| Locked quarantine, returns kept apart | 3.3, 6.10, 6.19 | Block quarantined, returned and suspect stock from sale |
| Recall immediately on notice, reconcile quantities | 6.28, 6.32 | List which customers got which batch (our target: within one hour) |
| Risk-based stock counts, investigate differences | 4.27, 4.28 | Cycle counts and variance reports |
| Validated system, authorised access, backups | 3.19–3.27 | Validation records, user roles, off-site backup |
| Cold chain +2 to +8 °C, monitored 3 times a day | Annex II | Cold-zone locations; link to temperature logs (test item for every vendor) |
| Narcotics and psychotropics locked, restricted | Annex III | Separate locations and access rights |

CDOB validation is the company's responsibility: the Apoteker Penanggung Jawab (responsible pharmacist) and QA must approve the test script and sign off validation before each go-live.

**What must connect.** The WMS must exchange data with our finance and invoicing system (orders, receipts, stock value), produce the BPOM reports below, and feed delivery notes with batch and expiry.

On top of CDOB, Peraturan BPOM No. 2 Tahun 2022 requires every PBF and PBF branch to report its receipts and distribution of medicines online to BPOM: quarterly for specified medicines and active ingredients, by the 25th of January, April, July and October, and monthly by the 10th of the following month for narcotics, psychotropics, precursors and certain commonly misused medicines [4].

---

## 3. The options in detail

**So what:** All four can do the basic job; they differ in pharma depth, cost and local support.

**Odoo Enterprise.** Odoo tracks stock by lot with an expiry date, best-before date, removal date and alert date; a receipt cannot be confirmed without a lot number; and the FEFO picking rule can be set per location or product group. It raises alerts on expiring lots [9]. Its documentation does not say that expired lots are blocked from picking, so this must be configured and tested. Odoo is sold in Indonesia per user per month [14] and implemented by partners. We assume the Custom plan, because the system must connect to our finance system and BPOM reporting; confirm with the partner whether the cheaper Standard plan is enough.

**Microsoft Dynamics 365 Supply Chain Management.** A full supply-chain system with a warehouse app for handheld scanners [19]. It sets an expiry date per batch, supports FEFO and "sellable days" per customer so short-dated batches are not shipped, and can mark a batch unavailable so it cannot be reserved, picked or shipped [21][22]. Batch tracking must be switched on when a product is first created [22]. Its list price is USD 210 per full user per month, billed yearly [11]; scanner devices can use a device licence at USD 85 per month, with a minimum of 20 full users [12][13].

**SAP Business One with Produmex WMS.** Produmex is a warehouse add-on aimed at life sciences: batch and expiry, FEFO, quality status, recall with forward and backward tracing, GS1 labels, temperature-zone picking, audit trail and multiple warehouses [10]. Prices are not published.

**Oracle Warehouse Management Cloud.** A standalone cloud warehouse system that sits alongside an existing ERP. Oracle's December 2026 price list shows named-user prices of USD 75 and USD 550 per month (minimum 20), but does not clearly say which applies [16]; a pricing-research site treats it as quote-based [20].

**Not shortlisted.** SAP S/4HANA Extended Warehouse Management is only sensible if we already run S/4HANA. Local vendors such as HashMicro market to pharma but publish no warehouse pharma features, prices or pharma customers.

---

## 4. Cost estimate

**So what:** Odoo's likely 5-year cost is about Rp6.9 billion against Rp26.6 billion for D365. For Odoo, hardware and our own team are about half the cost, so the software choice is not the only lever.

**Method.** 5-year total cost = one-off costs (implementation services, hardware, internal team and validation) + 5 × yearly costs (licences, hosting, partner support). Working exchange rate Rp18,400 per USD (Bank Indonesia JISDOR reference rate Rp18,423 on 11 December 2026 [23]).

**Inputs**

| Input | Likely value | Source |
|---|---|---|
| Users | 24 office users + 48 handheld scanners | Assumption (4 scanners per site) |
| Odoo Custom plan | Rp255,000 per user per month (Rp203,000 promotional) | [14][15] |
| Odoo services | 1,660 hours at Rp610,000/hour | Odoo's own rate [15]; hours estimated |
| D365 licences | 24 × USD 210 + 48 × USD 85 per month | [11][12] |
| D365 services | 5,760 hours at USD 70/hour | Estimate; no published rate |
| Hardware, 12 sites | USD 120,000 | Estimate, USD 10,000 per site |
| Internal team and validation | USD 70,000 (paid in rupiah) | Estimate |
| Partner support | 15% of services per year | Estimate |

**Results (USD)**

| | Odoo likely | D365 likely |
|---|---|---|
| Licences per year | 11,974 | 109,440 |
| One-off costs | 245,033 | 593,200 |
| Running costs per year | 26,229 | 169,920 |
| 5-year total | 376,177 (Rp6.92bn) | 1,442,800 (Rp26.55bn) |

Low and high cases are shown in the executive summary. The figures that move the answer most are the D365 partner rate and hours, and for Odoo the hardware and internal team.

**Currency.** D365's published prices and our assumed partner rate are in US dollars; Odoo's Indonesian licences and Odoo's service rate are in rupiah, leaving only hardware and hosting in dollars. If the rupiah weakens a further 10% (to about Rp20,240), the 5-year D365 cost rises by about Rp2.5 billion (+9.5%) and Odoo's by about Rp0.3 billion (+4%) (estimate; internal team cost treated as rupiah).

---

## 5. Rollout time

**So what:** We can have all 12 warehouses live in roughly a year with Odoo.

Published experience puts a warehouse system go-live at about six to eight months [17], and under five months is achievable when the first site is built as a reusable template [18].

| Phase | Odoo | D365 |
|---|---|---|
| Selection and CDOB test | 2–3 months | 2–3 months |
| Build, validate, pilot at main hub | 4–6 months | 6–9 months |
| Remaining 11 sites in 4 waves | 4–6 months | 4–6 months |
| **Decision to all 12 live** | **10–15 months** | **12–18 months** |

If the Board decides by end of January 2027, Odoo would be live at all sites between about November 2027 and April 2028.

---

## 6. Implementation plan

| Phase | What | Owner | By when | Cost (Odoo likely) |
|---|---|---|---|---|
| 0. Prepare | Confirm current finance system; write CDOB test script; clean product and batch master data | Supply Chain Manager, APJ | Feb 2027 | Internal |
| 1. Select | Two Odoo partners, one D365 partner and one SAP Business One + Produmex partner run the test and quote; reference visits | Supply Chain Manager, APJ, IT | Mar 2027 | Internal |
| 2. Build and pilot | Template design, integration with finance, validation, scanners, go-live at main hub | Partner, project lead, APJ | Sep 2027 | Rp1.44bn (~USD 78k) |
| 3. Roll out | 11 sites in 4 waves | Project lead, branch heads | Jan–Mar 2028 | Rp3.07bn (~USD 167k) |
| 4. Run | Support, BPOM reports, recall drills | IT, QA | Ongoing | Rp0.48bn/yr (~USD 26k) |

Phase costs come from the cost model: pilot = template services (1,000 hours at Rp610,000, Rp610 million or USD 33,152) + main-hub hardware (USD 10,000) + half the internal team cost (USD 35,000); rollout = site services (660 hours, Rp403 million or USD 21,880) + hardware for 11 sites (USD 110,000) + the other half of the team cost (USD 35,000).

---

## 7. Risks

| Risk | Likelihood | Impact | Response |
|---|---|---|---|
| Expired stock not blocked in Odoo | Medium | High | Make it a pass/fail test item; validate the configuration |
| Poor master data (batches, locations) | High | High | Clean data before pilot; count every site before go-live |
| Cost overrun from customisation | Medium | Medium | Fixed-price template; change board |
| Rupiah weakens further | Medium | Medium (Odoo) / High (D365) | Contract partner services in rupiah; fix licence prices for the contract term |
| Staff resist scanners | Medium | Medium | Train super-users per site; go-live support |
| BPOM inspection during transition | Low | High | Run spreadsheet in parallel for one month per site |

---

## 8. Not confirmed and assumptions

**Assumptions:** (A1) No SAP, Oracle or Microsoft ERP today; finance runs on a separate accounting package that the WMS will connect to. (A2) 12 warehouses, about 72 system users, some cold-chain and narcotics stock. (A3) Budget suits a mid-market solution.

**Not confirmed:**
- The full technical annex of Peraturan BPOM 20/2025 was not read; clause numbers above are from the 2019 guideline. Settle by reading the annex on JDIH BPOM.
- Whether Odoo can block expired and quarantined lots from picking without custom work; SAP Business One + Produmex prices; Oracle's exact price line; Indonesian pharma references for any option.
- Which Odoo plan (Standard or Custom) the integration needs.
- Implementation hours, partner rates, hardware and hosting costs are estimates. Settle with partner quotes.
- Rp18,400 per USD is a working rate from 11 December 2026; the rupiah has been weakening.
- Whether Microsoft bills D365 in Indonesia in rupiah or US dollars was not checked; settle with the D365 partner quote.

---

## Sources
1. BPOM, "BPOM Tetapkan Peraturan Terbaru Tentang Standar Cara Distribusi Obat yang Baik", 8 Aug 2025. https://www.pom.go.id/siaran-pers/bpom-tetapkan-peraturan-terbaru-tentang-standar-cara-distribusi-obat-yang-baik
2. Peraturan BPOM No. 20 Tahun 2025, Article 4 (unofficial text). https://api-law.crpg.info/peraturan/perban/20/2025/pasal/4
3. Peraturan Kepala BPOM No. 9 Tahun 2019, Pedoman Teknis CDOB, JDIH BPK. https://peraturan.bpk.go.id/Download/175439/Peraturan%20Kepala%20BPOM%20Nomor%209%20Tahun%202019.pdf
4. Peraturan BPOM No. 2 Tahun 2022, Pelaporan Kegiatan Industri Farmasi dan PBF, 7 Jan 2022. https://peraturan.bpk.go.id/Download/218531/Peraturan%20BPOM%20Nomor%202%20Tahun%202022.pdf
5. news.sah.co.id, "Standar Cara Distribusi Obat yang Baik (CDOB)", 15 Oct 2025. https://news.sah.co.id/standar-cara-distribusi-obat-yang-baik-cdob/
6. Apps Run The World, Enseval Putera customer profile, accessed Dec 2026. https://www.appsruntheworld.com/customers-database/customers/view/enseval-putera-indonesia
7. Apps Run The World, Anugrah Argon Medica customer profile, accessed Dec 2026. https://www.appsruntheworld.com/customers-database/customers/view/anugrah-argon-medica-indonesia
8. Apps Run The World, Kimia Farma customer profile, accessed Dec 2026. https://www.appsruntheworld.com/customers-database/customers/view/kimia-farma-indonesia
9. Odoo documentation, "Expiration dates". https://www.odoo.com/documentation/master/applications/inventory_and_mrp/inventory/product_management/product_tracking/expiration_dates.html
10. Boyum IT, "Produmex WMS for Life Sciences", v02.2020. https://www.boyum-solutions.com/wp-content/uploads/2025/09/produmex_wms_for_life_sciences_en.pdf
11. Microsoft, "Dynamics 365 Supply Chain Management pricing". https://www.microsoft.com/en-us/dynamics-365/products/supply-chain-management/pricing
12. Encore Business Solutions, "D365 Finance & Operations license pricing", 27 Feb 2026. https://www.encorebusiness.com/blog/d365-finance-and-operations-license-pricing/
13. Microsoft, Dynamics 365 Licensing Guide, June 2025. https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/final/en-us/microsoft-brand/documents/Dynamics-365-Licensing-Guide-June-2025.pdf
14. oec.sh, "Odoo pricing in Indonesia", verified 18 Oct 2026. https://oec.sh/odoo-pricing/indonesia
15. HashMicro, "Harga Odoo", rates checked 25 Nov 2026. https://www.hashmicro.com/id/blog/harga-odoo/
16. Oracle, Fusion Cloud Global Price List, 10 Dec 2026. https://www.oracle.com/latam/a/ocom/docs/corporate/pricing/oracle-fusion-cloud-global-price-list.pdf
17. MHI Solutions Community, "Rolling out a WMS", 23 May 2024. https://www.mhi.org/blog/66366/rolling-out-a-wms
18. Source Logistics, "How to implement a WMS in 5 months", 13 May 2026. https://blog.sourcelogistics.com/how-to-implement-a-wms-in-5-months-without-breaking-your-future-rollout
19. Microsoft Learn, "Warehouse mobile devices workspace". https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/mobile-device-workspace
20. ERP Research, "Oracle WMS Cloud pricing", 2026. https://erpresearch.com/erp-add-ons/wms/oracle-wms-cloud/pricing
21. Microsoft Learn, "Batch disposition codes", retrieved Nov 2026. https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/batch-disposition-codes
22. Microsoft Learn, "Master planning for products with limited shelf life", retrieved Dec 2026. https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life
23. Kontan, "Kurs Rupiah Kembali Melemah ke Atas Rp 18.400 Per Dolar AS, Jumat (11/12)", 11 Dec 2026. https://pusatdata.kontan.co.id/news/kurs-rupiah-kembali-melemah-ke-atas-rp-18400-per-dolar-as-jumat-1112


---
CHAT HANDOVER:

**Recommendation:** go with Odoo Enterprise, implemented by an experienced Indonesian partner. Pilot at the main hub, then the other 11 warehouses in four waves. Sign only if Odoo passes a two-day CDOB test on our own products. If it fails, take Microsoft Dynamics 365 Supply Chain Management. If finance already runs on SAP, Oracle or Microsoft, use that vendor's warehouse module instead.

**The 3 numbers that matter**
- **5-year cost (likely case):** Odoo about Rp6.9 billion, D365 about Rp26.6 billion.
- **Time to all 12 warehouses live:** Odoo 10–15 months, D365 12–18 months.
- **Budget to approve:** Rp4.51 billion one-off plus Rp0.48 billion a year. Released in two gates: Rp1.44 billion now for selection and the pilot, and Rp3.07 billion after the pilot passes (around September 2027).

**Decision needed:** the Board approves the gated budget by Friday 29 January 2027. Confirm first which system finance runs today; it can change the choice.

**Not confirmed**
- I could not read the full technical annex of the new CDOB rule (Peraturan BPOM 20/2025). The detailed requirements come from the 2019 guideline it replaced.
- It is not confirmed that Odoo can block expired stock from picking without custom work. This is a pass/fail item in the test.
- SAP Business One + Produmex and Oracle have no published prices.
- No Indonesian pharma-distributor references found for any option.
- Implementation effort, hardware and internal costs are estimates. Rate used: Rp18,400 per USD.

**File:** WMS-recommendation-12-warehouses.docx (also final-report.md). It is written in English, the language you wrote in.

Reviewed in 5 rounds, as you asked. The reviewer passed it on round 5. Earlier rounds caught a stale exchange rate and a weekend decision date; both fixed. Say "review it 3 times" or "keep reviewing until it's done" to change this next time.
