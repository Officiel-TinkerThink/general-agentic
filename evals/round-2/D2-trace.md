# D2 trace

- **Skill used:** `plan` (with `do` references). The description matches "plan a 4-day family trip to Bali" almost word for word. `do` would also match; plan's settings add to it.
- **Size:** Standard. This is plan's default, and the trip is domestic and short. No request to be thorough.
- **Searches:** 16 web searches and 21 page fetches. Two fetches failed or were thin: tiket.com was blocked by robots.txt, and several articles lacked the needed fields.
- **Deliverable placement:** the plan is in the reply under the chat answer. Plain chat with no file saving, and the `do` skill says "artifact if available, otherwise in the reply". No file was saved.
- **Lengths:** chat answer 182 words (limit 200). Deliverable about 1,050 words with link URLs excluded (limit about 1,200).

## Review pass (self, without sub-agents) and fixes
1. **Taksaka backup cost was wrong.** It said "adds about Rp 2M". The real range is 8 × (560–720k − 325k), which is Rp 1.9–3.2M. Changed to "Rp 2–3 million" and said plainly that it breaks the budget.
2. **Removed an unsourced claim** that Taman Sari is "managed separately" from the Kraton. Both are on the Kraton tourism site.
3. **Softened an unsourced dress-code detail** (shoulders and knees) to "modest clothes".
4. **Added that train times are not confirmed.** Taksaka times changed on 1 Dec 2026, so the Fajar Utama times (from a 2026 timetable) may change too.
5. **Checked all arithmetic with code.** Subtotal 7,140k, 10% buffer 714k, total 7,854k. Borobudur 390k, Prambanan 150k, train 2,600k.
6. **Moved Merapi jeep from base plan to optional.** The first draft budget (two car days plus jeep) came to about Rp 8.14M before the buffer, so it was over budget. The 10% buffer rule forced the cut, and I kept the jeep visible as a priced option.

## Where the plugin was unclear, conflicting or led me wrong
- **The 10% buffer rule clashes with a hard total budget.** Rule: "budgets get about 10% buffer". The person said 8M total, so the buffer has to fit inside 8M, which means planning to about 7.27M. The skill doesn't say whether the buffer sits inside or on top of a stated cap. I put it inside, and that cost the kids the Merapi jeep. One line in plan/SKILL.md would settle it: "If the person gave a hard budget, the plan plus buffer must fit inside it."
- **Plan skill omits saving.** The plan skill never mentions saving a file. The `do` skill says save Standard results "when you can", and in plain chat use an artifact. The RUN-PROMPT's "if the skill says to save a file" was therefore ambiguous for a skill that inherits from `do` but doesn't repeat it.
- **Tables-of-4-columns rule versus the plan shape.** A day-by-day table with Day | Morning | Afternoon | Evening is exactly 4 columns but cramped on a phone with real content. The costs table needed a "Working" column to show arithmetic, also 4 columns. The rule held, but the itinerary cells got long. Maybe allow a list format for itineraries.
- **"Realism check (critic)" lives under settings, but with no critic it isn't wired into the self-review fallback.** The method's step 4 fallback list (deliver, cover every part, facts, sums, length) doesn't mention the plan-specific checks: day-of-week closures, travel times, rest. I applied them only because I read the settings line. The fallback should say "plus this skill's own review checks".
- **Source placement versus length.** "Sources at the end of sentences or sections" plus every price sourced plus a 1,200-word cap means link text eats the budget. It's unclear whether URLs count toward the word limit. I excluded them.
- **Language rule.** The rule is "write it in the language of the people who will use it". The family is Indonesian but typed in English. I followed the person's language (English) and kept Indonesian place and class names. The rule could say "the language the person wrote in, unless the deliverable goes to someone else".
- **Future-dated prices.** The trip is 6+ months away and 2027 prices don't exist. The skill says "current and dated" but gives no guidance for future trips. I labelled all prices as 2025–26 estimates. A line like "for future dates, use the latest published prices and say so" would help.
- **Ask-questions rule worked well.** No questions were needed: dates, origin, party and budget were all given.
