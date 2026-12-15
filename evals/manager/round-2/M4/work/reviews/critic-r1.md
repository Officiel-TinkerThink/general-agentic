# Critic review, round 1 (draft-v1)
**Verdict:** REVISE

**Coverage of the request:**
- Recommend a WMS -> covered (Odoo, fallback SAP B1 + Produmex)
- 12 warehouses -> covered (users, scanners, waves)
- Batch and expiry tracking -> covered (CDOB table, vendor features)
- Meet CDOB -> covered (2025 rule, clause table); audit trail for the pick untested, but staged
- Compare real options -> partly: HashMicro has no rollout time in the table
- Rough cost -> covered, but the Board ask (Rp1.4 miliar) has no derivation
- Rollout time -> covered
- Which one you'd pick -> covered

**Must fix:**
1. Executive summary is 463 words; limit 450. Cut to <=450. [WRITE]
2. The decision amount "likely Rp1.4 miliar" for fit test + pilot is not derived anywhere; compute the phase 0-2 cash (implementation share to pilot, licences for pilot users, scanners for 2 sites) and show it in the cost section. [ANALYSE]
3. HashMicro row says rollout "not published": every option in the table needs a timeline or moves to "considered and dropped". Give it the same method-based estimate, labelled. [WRITE]
4. Year-1 cash assumes all 60 users licensed from month 1, though sites go live in waves through early 2028; this overstates year-1 for every option. Either ramp licences or say plainly that year-1 is a ceiling. [ANALYSE]

**Should fix:**
1. The break-even rests on "Rp10 miliar per warehouse" and an unknown current write-off rate; add a first action: measure the last 12 months' expired/damaged write-off per warehouse, so the Board can check the payback.
2. Partner choice matters as much as software in Indonesia: add "partner with PBF/CDOB references" as a fit-test criterion.
3. "Cost differs by a factor of four" is unclear when HashMicro is 14x lower; say "among the three international options".

**Likely follow-up question from the reader:** "How much do I approve now, and what is it for?" Not answered with a derivation.

**Research needed:** None that changes the pick; Indonesian quotes come from the fit test.
