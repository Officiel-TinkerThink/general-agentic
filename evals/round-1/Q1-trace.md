# Q1 trace: "quick: what's the difference between a PBF and an apotek? ..."

## Skill chosen and why
- **Chosen: `do`.** Close second: **none**, meaning answer as plain chat with no skill. `research` was third.
- Why `do`: its description says "any work request" and "figure out something", and its effort table has a Quick tier that explicitly lists "a definition, a quick fact". No other skill fits a definitional question. `research` triggers on "find out about / get the facts on" but defaults to Standard, which needs a full report. That is clearly wrong for "quick:".
- Honest view: in real use, Claude would most likely load **no skill** here. The `do` description sells "a finished, checked result **instead of a chat answer**" and lists makeable outputs (report, letter, plan, spreadsheet). It never mentions questions, definitions or explanations. Those appear only in the body and in references/effort-levels.md, which the model sees only after loading the skill. So the Quick tier is hard to reach from the description alone. For this message that is arguably fine: plain Claude would give a similar answer. But it means the plugin's "research quick facts with sources" behaviour (searching instead of answering from memory) will often not happen.

## Size chosen
- **Quick.** The user said "quick", the effort table says "Their word wins", and it is a single explain-a-term question.

## Searches and fetches
- WebSearch: 3 (PBF regulation; Apotek regulation; 2021 risk-based licensing check). This fits the Quick tier's 1 to 3.
- WebFetch: 4 attempted, 3 succeeded:
  - Permenkes 34/2014 (amendment)
  - Permenkes 9/2017 (Apotek)
  - Permenkes 1148/2011 via peraturan.go.id
  - The jdih.kemkes.go.id copy of 1148 failed (client error).
- Quick tier says "1 to 3 searches" but sets no fetch limit. I fetched primary PDFs because search snippets alone gave no usable facts. That is reasonable, but the skill doesn't say whether fetches count.

## Questions I would have asked
- None. Nothing here is ambiguous enough to ask about, and the skill's "ask almost nothing" rule fits.

## What self-review caught (the one pass against quality-bar.md)
- Assumption check: I first wrote "the PBF is you". The user's company is a drug distributor, which in Indonesia is almost always a PBF, but I can't be sure, so I softened it to "usually you".
- Stale-law risk: the 2011 and 2017 regulations predate 2021 risk-based licensing (PP 5/2021, Permenkes 14/2021). I added a line that licensing now runs through OSS, so the answer doesn't read as current when only the substance is current. Not verified: whether newer rules after the 2023 Health Law (UU 17/2023, PP 28/2024) changed any of this. I chose not to dig deeper at Quick size, and the reply hedges with "check with your apoteker penanggung jawab".
- Unsupported claim check: "an apotek buying in bulk to resell is a red flag" is my inference from Permenkes 9/2017 Pasal 17 (apotek-to-apotek supply only to cover shortages). I kept it, framed as practical advice rather than a quoted rule.
- Length: the Quick tier says "a few lines to half a page". My reply is about half a page with a table. That is at the upper edge, and I kept it because the manager is likely to forward it to the sales hire.
- Language: the user wrote in English, so I answered in English, keeping the Indonesian terms (eceran, surat pesanan, SIPA) the sales guy will hear.

## Where the skill instructions were unclear, contradictory or unhelpful
1. **Triggering gap (biggest issue).** The `do` description is all about deliverables ("instead of a chat answer", report/letter/plan). Quick questions are a large share of what non-technical users type, yet the description gives no signal that the skill handles them. So either the skill doesn't load (and its sourced-quick-answer behaviour is lost), or it loads and the description's framing pushes toward over-producing. Suggestion: add "also quick questions and explanations: answers them directly, checking current facts" to the description, or accept that Quick questions are out of scope and remove the Quick tier's claim.
2. **"Instead of a chat answer" vs the Quick tier saying "Answer directly".** These pull opposite ways. For a quick question, a chat answer *is* the finished product. The skill should say so explicitly ("for a question, the answer itself is the deliverable").
3. **"Never end with 'Would you like me to...?'" (Promise 1) vs "At most one offer of a useful next step" (Step 6).** Ending a Quick answer with an offer ("Want me to turn this into a cheat sheet?") is allowed by Step 6 but looks like what Promise 1 forbids. I read it as "don't offer *instead of* doing the work" and kept one offer, but the wording invites both over-literal reading (no offer ever) and the opposite.
4. **Step 6 handover order doesn't fit Quick.** "What I assumed / What I could not confirm / What is left for you" as labelled sections would be heavy for a 10-line answer. The skill doesn't say to fold these in or drop them for Quick. I folded them into the prose (the "usually you" hedge and the compliance line).
5. **Search vs fetch budget.** Quick says 1 to 3 searches but nothing about fetches. Indonesian regulation searches return mostly PDF links, so fetches were needed. Clarify whether "searches" means total web calls.
6. **When the model already knows the answer.** Quick says to search only "if the answer depends on facts that change (prices, laws...)". A definition grounded in law is borderline: the definitions are stable, but the law cited could have been replaced. The skill gives no guidance on stable-but-legal facts. I searched, and it was worth it (I confirmed the retail ban, the toko-obat restriction and the SP/SIPA rule against primary text), but another reading would skip searching entirely.
7. **Sources format for chat.** The skill says "every important fact carries its source (a link...)" but not how to show sources in a short chat reply. I used one sentence naming the regulations plus a sources block at the end. A one-line convention for Quick answers would help consistency.
8. **Minor: "No files unless asked" (Quick) is clear and I followed it.** No Q1-files folder was created.
