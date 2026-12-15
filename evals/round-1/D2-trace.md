# D2 trace: Yogyakarta family trip (plan skill)

## Skill chosen and why
**`plan`**. Its description ("trip itinerary ... with timeline, checklist, costs and backups") and its very first example ("plan a 4-day family trip to Bali in March") are almost word for word the user's request. `do` also matches ("plan"), so Claude might load `do` instead. That would be fine, because `plan` points straight back to `do`'s method and references anyway. I read `plan/SKILL.md`, `do/SKILL.md` (plan says "same as the do skill" and names its references), and `do/references/effort-levels.md`, `deliverables.md` and `quality-bar.md`. The agents were not used, since sub-agents were off in this setting.

## Size chosen
**Standard.** The plan skill says Standard by default and Deep for "international trips". This is domestic, and effort-levels.md lists "plan an event, week or trip" under Standard. Review: one self-review pass as a "strict fresh reader", plus a second skim after the fixes (Standard allows up to 2 rounds).

## Questions I would have asked
**None.** Dates (late June), people, starting city and budget were all given. The remaining gaps (exact dates, train or plane, hotel level) are ones where a wrong guess doesn't ruin the plan, so I stated them in one "Assumed" line at the top, as the skill says.

## Searches and fetches (25 total: 12 searches, 13 fetches)
Searches:
1. Taksaka executive fare, Jakarta to Yogyakarta, 2026
2. Borobudur ticket 2026, children, climbing
3. 2026/2027 school calendar, June 2027 holiday, DKI
4. Jogja car rental with driver 2026
5. Prambanan ticket 2026
6. Taman Pintar ticket 2026
7. Merapi jeep 2026 prices
8. Jogja car rental with driver, 12 hours, fuel included
9. Economy trains Jakarta to Jogja (Progo and others) 2026
10. KAI full fare for children aged 3+
11. Family hotels near Malioboro with a pool
12. Innova with driver, Jogja, 2026

Fetches: Dealls (Taksaka), Metro TV (Borobudur), Trip.com (2027 school holidays), GridOto (rental, 2023), Metro TV (Prambanan), CNN (Taman Pintar), Telkomsel (Merapi jeep), Moladin (rental, undated), Bisnis.com (holiday fares), Dealls (Progo), detik (children's train fares), detikJogja (kid-friendly hotels), Metro TV (Gembira Loka), Carmudi (rental, 2024).

Note: I went 1 to 2 fetches over the roughly 25 target, mostly chasing a sourced 2026 car-with-driver price, which I never found.

## What the self-review caught (and what I changed)
1. **Budget blow-out from the obvious transport choice.** My first instinct was the Taksaka executive train. But children aged 3+ pay full fare, so 8 tickets × Rp 560 to 720k ≈ Rp 4.5 to 5.8 juta. That is most of the budget on trains alone. I switched to Progo economy (Rp 270k) and made that the headline catch.
2. **The first full costing came to about Rp 9.2 juta**, over budget. I cut it down by moving Gembira Loka to optional, using a cheaper hotel tier and a cheaper car estimate, and dropping a second taxi buffer. It ended at Rp 7.8 juta. I told the user plainly that this is tight, and listed exact savings levers in the backups.
3. **Peak season.** The research showed DKI school holidays start on 26 June 2027, so I anchored the dates there. I put weekday visits on Borobudur and Prambanan days and said the Sunday would be crowded.
4. **Booking deadlines.** I worked out the KAI H-45 dates (12 May and 16 May 2027) and checked the weekdays by script.
5. **Day 4 timing.** The return Progo leaves at 13:10, so I fitted a half-day activity (Taman Pintar opens 08:30, and is near Lempuyangan and the hotel) with bags stored at the hotel.
6. **Unresearched sights removed.** I had pencilled in the Kraton (palace) and Taman Sari (water castle) but hadn't checked their hours or closed days. The plan skill's realism check forbids "nothing scheduled when it is closed", so I dropped them instead of guessing.
7. **Day 3 departure time.** It was missing, so I added "07:00 leave" for the 08:00 jeep.
8. **Things I marked unconfirmed:** the car-with-driver price (newest source is 2023 to 2024), the Progo fare and times (the source's station list contradicts its own timetable), Prambanan's closing time, driving times, and whether the Borobudur climbing ticket includes the grounds.
9. **Senja Utama wording.** I had called it "economy", but the source doesn't give its class, so I reworded it.

## Where the skill instructions were unclear, contradictory or unhelpful
1. **"Plan" vs "do": two skills match equally.** `do`'s description explicitly claims "plan", and `plan` duplicates `do`'s method in condensed form. The model may load either, or both. If `do` loads alone, the plan-specific settings (realism check, "never book") are only reachable if the model happens to open `plan`. Consider narrowing `do`'s description to "anything not covered by the specific skills", or having `do` route explicitly ("if it's a plan, follow plan/SKILL.md settings").
2. **The skill reads files in another skill's folder by relative name.** `plan` says "use the Plan shape from the `do` skill's `references/deliverables.md`" and "quality bar in the `do` skill". In claude.ai a skill can't always read another skill's reference files; that depends on the packaging. The fix is to inline the Plan shape and the ~20-line quality bar into `plan/SKILL.md`, or copy the references into each skill.
3. **No guidance on budget-constrained trade-offs.** The quality bar says "total cost within budget", but nothing says what to do when the natural plan is over budget: cut silently, show two tiers, or flag it. I chose "fit the budget, show the levers". A line such as "if the budget is tight, say so up front, show what you cut and the cost of upgrades" would make this consistent.
4. **"Sources on every important fact" vs readable chat output.** For a family trip, a 13-link source list at the bottom is heavy for a non-technical parent. Step 6 says "do not list every source in the chat if they are already in the document", but in a plain chat there is no separate document. It's unclear whether the plan should go in an artifact (Step 4 says "in a plain chat, put the result in an artifact or a clean block"). I produced a clean Markdown block with sources at the end. A rule like "sources inline as short links, or a collapsible list" would help.
5. **"Checklist with owners".** For a single parent planning a family trip, every owner is "You", so the column adds nothing. The template should allow dropping owners when there's only one person.
6. **Old prices vs the "current and sourced" demand.** For travel 6 months ahead, the newest sources are 2025 to 2026 prices. The skill doesn't say how to present future-dated costs. I added "prices from articles dated 2024 to 2026" in the could-not-confirm line. A short instruction would help: "for future events, state the date of each price and add a buffer".
7. **No buffer rule.** The deliverable template asks for "costs table with a total" but not for a contingency line. With 200k spare the plan is fragile. The skill could say "aim to leave about 5 to 10% of budget as buffer, or say clearly that there isn't one".
8. **Research cap vs Standard.** Standard says "1 to 3 researchers × 5 to 15 searches". Without sub-agents, a trip like this needs about 20 to 25 lookups (transport, 5 attractions, hotel, car, holidays). That was fine here, but the self-research path gives no explicit number, so a model could do 3 searches and call it Standard.
9. **Missing safety or practical prompts for family travel**, such as kids' ID for trains or travel insurance. These aren't strictly needed, but the "obvious next question" line in the quality bar is the only hook for them.
10. **Language rule.** The quality bar says to match the person's language. They wrote in English, so I answered in English. A Jakarta parent might prefer Indonesian, but the rule is clear and I followed it.
