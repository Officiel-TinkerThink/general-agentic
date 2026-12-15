# D2 trace: Yogyakarta family trip

- **Skill used:** done-for-you:plan. The description says "plan a 4-day family trip to Bali" almost word for word. Its method and references come from do.
- **Size chosen:** Standard. This is the plan default for a domestic trip, so it is not Deep. The chat answer is about 210 words. The deliverable is about 1,000 words and goes in an artifact, because it is over 600 words in plain chat. No file was saved, because plain chat can't save one.
- **Searches:** 14 WebSearch calls and 17 page reads. Search then stopped: the shared turn limit of 200 WebSearch calls ran out. Two planned searches did not run: the Fajar Utama schedule and Kraton opening hours. I got the Kraton Monday closure by reading a Traveloka page instead.
- **Review, done myself without sub-agents:**
  1. I fixed the "still over" figure for the executive-only case from Rp 1.5–2.5M to Rp 1–2.5M, after recalculating.
  2. I moved the Kraton off Monday because it is closed on Mondays.
  3. I put Borobudur on Tuesday because the climb can close on Mondays.
  4. I dropped the Merapi jeep from the base plan and made it a conditional swap so the base plan fits the budget with a 10% buffer. The first draft totalled about Rp 8.25–8.5M.
  5. I checked every sum: subtotal 7,185,000 plus buffer 715,000 gives 7,900,000.
  6. I flagged the return train time as not found.

## Where the plugin was unclear, conflicting or led me wrong
1. **"Budget at peak prices" versus "keep total + 10% within budget" leaves no way out when the two can't both hold.** At peak executive fares the trip cannot fit Rp 8M. The skill doesn't say whether to make the plan assume the cheaper class that fits the budget (my choice) or present it at peak and say it is over. I assumed economy at a holiday rate and put the executive case under "what could push it over". A one-line rule would help here: "if the budget only fits under a condition, state the condition as the deciding step".
2. **The "earliest sensible booking date" rule doesn't fit products with a fixed sales window.** KAI only sells tickets 30 to 45 days ahead, and the sources conflict: Lebaran H-45 versus Republika's 1 Nov sale date for 1 Dec departures. The guidance is generic, "book when sales open". I used the H-45 date (14 May) as "start checking". A note telling Claude to give a "start checking from" date when the window is uncertain would help.
3. **Research list versus search budget.** The plan skill asks for opening hours, prices, travel times, holidays, weather and seasonal issues for every site. That is easily more than 20 lookups. Without sub-agents there is no per-job search cap or priority order. Here the environment cap cut research short. The skill should rank what to verify first: transport price and availability, then closures by day of week, then ticket prices, and weather last.
4. **Weather.** The skill says to research it, but I ran out of searches, so "usually dry" is general knowledge without a source. The skill doesn't say what to do with unsourced common knowledge.
5. **Organisation checklist columns** (owner and by when) don't apply to a family trip. I used When | What. This is fine, but the plan skill's deliverable and the method line "organisation checklists get an owner" could confuse a literal reader.
6. **Artifact handling in plain chat.** The skill doesn't say whether sources go in the chat answer or only in the artifact. I put them only in the artifact so they aren't repeated ("say each fact once"). The do skill's "In chat, name the source in a few words with its link" pulls the other way.
7. **Kids' pricing nuances**, such as age bands and the zoo's height rule, are not prompted anywhere. A line for family plans saying "check child fares and age or height cut-offs" would help, because these often change the total.
