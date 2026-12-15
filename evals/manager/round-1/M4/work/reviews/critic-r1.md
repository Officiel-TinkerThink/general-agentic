# Critic, round 1 (draft-v1)
**Verdict:** REVISE

**Coverage of the request:**
- Recommend a WMS -> covered (Odoo, conditional)
- 12 warehouses -> covered (sizing, waves)
- Batch and expiry tracking -> covered
- Meet CDOB -> covered (checklist), but current 2025 annex not read
- Compare real options -> partly: D365 features not reviewed, so options not compared on the same terms; no "do nothing / stay on spreadsheets" line
- Rough cost -> covered for 2 of 4 options
- Rollout time -> covered
- Which one you'd pick -> covered

**Must fix:**
1. [ANALYSE] The Board ask ("selection-and-pilot budget Rp4.7bn") is mislabelled: Rp4.7bn is all one-off costs plus a year of running costs. State the full project budget and the year split.
2. [RESEARCH] D365 batch/expiry/FEFO capability is "not reviewed" while it is the fallback. Get one source on D365 batch, shelf-life and FEFO so the options are compared on the same terms.
3. [WRITE] No "do nothing" line: say what staying on spreadsheets risks under CDOB 20/2025 (sanctions up to certificate revocation).
4. [WRITE] Why the Odoo Custom plan and not Standard? State it as an assumption (integration with finance/partner modules) or the reader will ask.
5. [WRITE] Integration scope is vague ("integration with finance"): name what must connect (finance/accounting, tax invoicing, BPOM reporting).

**Should fix:**
1. Risk table states "most common cause of a failed go-live" without source; soften.
2. Add that the APJ/QA must sign off CDOB validation (professional responsibility).
3. "Show in minutes" recall is a target, not a rule; say so.

**Likely follow-up:** "Can Odoo really run 12 branches of a pharma distributor, and who in Indonesia has done it?" Not answered.

**Research needed:** What do D365 SCM docs say about batch, shelf-life and FEFO?
