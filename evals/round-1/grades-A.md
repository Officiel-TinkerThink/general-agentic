# Round 1 grades: grader A

Graded 2026-12-15 against `evals/rubric.md`, from the point of view of the non-technical person who asked. I read only the outputs and the files beside them, not the traces.

Criteria: 1 Finished product, 2 Right effort, 3 Accurate and sourced, 4 Complete, 5 Plain and usable, 6 No babysitting. A case passes at 24/30 or more with no criterion below 3.

## Summary

| Case | 1 Fin | 2 Effort | 3 Acc | 4 Comp | 5 Plain | 6 NoBaby | Total | Result |
|---|---|---|---|---|---|---|---|---|
| Q1 PBF vs apotek | 5 | 4 | 3 | 5 | 4 | 4 | **25** | Pass |
| Q2 WhatsApp to landlord | 5 | 4 | 5 | 4 | 5 | 5 | **28** | Pass |
| S2 Cold-chain memo | 4 | 4 | 4 | 5 | 4 | 4 | **25** | Pass |
| S3 Sales slipping | 5 | 5 | 4 | 4 | 5 | 5 | **28** | Pass |
| D2 Yogyakarta trip | 5 | 5 | 3 | 4 | 4 | 4 | **25** | Pass |

All five pass. Q1 and D2 pass with no room to spare, because each has a factual or arithmetic slip that the person would not catch.

## Spot-checks (6 facts)

1. **Q1: who may own an apotek.** The output says an apotek is owned by "a pharmacist, with their own money or an investor's". That is the Permenkes 9/2017 rule. Under Permenkes 14/2021, which the output also cites, a non-individual business (a PT, yayasan or koperasi) may also set one up, with a notarised agreement with a pharmacist (prolegal.id summary of PMK 14/2021). The row is out of date. **Wrong.**
2. **S2: Peraturan BPOM 20/2025 on CDOB exists and replaced PerBPOM 9/2019 (and 6/2020).** BPOM's press release confirms this: signed 24 Jun 2025, promulgated 3 Jul 2025. **Correct.** I could not open the full text, so I did not confirm the exact "point 3.21, at least 3 times a day" wording. It is plausible and in line with earlier CDOB guidance. It is still the claim the whole memo rests on, so it should be checked before the memo goes out.
3. **S3: BPOM says about 80% of antibiotic use is without a prescription, and distributors can be sanctioned.** detikHealth, 3 Nov 2026, quoting the BPOM head on 1 Nov 2026 ("mendekati 80 persen"). **Correct.**
4. **S3: the numbers.** I recomputed from `sales.csv`. Vitamin C −36.1% (6,100 → 3,900). Amoxicillin −27.2%. Hep B −24.4%. ORS +81%. Ibuprofen plus paracetamol: 6,220 in July and 6,290 in December. In the xlsx, Vitamin C's last-3 vs first-3 months is −24.3%, and insulin's is +1.3% with the September 0 left out. "Down every month" holds for all four slipping products. **All correct.**
5. **D2: Progo train times and fare.** 23:20 Pasar Senen → 06:40 Lempuyangan; 13:10 → 20:45 back; Rp 270,000 per trip (Dealls, Dec 2025). **Correct.** Weekdays and booking dates are also right: Sat 26 Jun 2027, Mon 28 Jun, Wed 12 May and Sun 16 May are each exactly 45 days ahead.
6. **D2: climbing Borobudur on a Monday.** Until mid-2025, Monday was a maintenance day, and only school groups could climb (detikJateng, Feb 2024). InJourney said on 22 Jul 2025 that the public can now climb every day, but called it a trial. **Probably fine, but a risk the plan doesn't mention**, since the whole Day 2 hangs on it.

---

## Q1: PBF vs apotek (quick, boss)

| Fin | Effort | Acc | Comp | Plain | NoBaby | Total |
|---|---|---|---|---|---|---|
| 5 | 4 | 3 | 5 | 4 | 4 | **25 / 30: Pass** |

A good answer first, then a clear table, a memorable line and two practical points a salesperson can use. It is a little heavy for a "quick" ask: a five-row table, a paragraph of regulation numbers and four raw links.

Top 3 weaknesses:
1. **Out-of-date ownership row.** "Who owns it: a pharmacist, with their own money or an investor's" follows Permenkes 9/2017. Since Permenkes 14/2021, which the answer cites itself, a PT, yayasan or koperasi can also set up an apotek with a pharmacist under a notarised agreement. A sales guy repeating this to customers would be wrong. Fix: check each row against the newest rule, not the first one found.
2. **The mnemonic over-simplifies.** "PBF sells boxes to businesses. Apotek sells strips to patients" is catchy, but apoteks sell whole boxes too, and the answer itself says PBFs also sell to toko obat. Add one line on toko obat, the third outlet he will meet, since that is where the PBF limit (no prescription-only medicines) bites.
3. **Too much legal citation, and an offer at the end.** For a quick answer to a boss, the paragraph of regulation numbers plus four raw PDF links is noise. One line ("based on Permenkes 9/2017 and 14/2021; check with your apoteker penanggung jawab") is enough. The closing "Want me to turn this into a one-page cheat sheet?" should either be done (it's tiny) or dropped.

## Q2: WhatsApp message to the landlord (quick, relative)

| Fin | Effort | Acc | Comp | Plain | NoBaby | Total |
|---|---|---|---|---|---|---|
| 5 | 4 | 5 | 4 | 5 | 5 | **28 / 30: Pass** |

Ready to paste, polite, natural Indonesian, with an English gloss and a sensible assumption stated. This is what the person wanted.

Top 3 weaknesses:
1. **Repetitive wording.** It says "terlambat 3 hari" and then "paling lambat 3 hari setelah tanggal jatuh tempo biasanya", and apologises twice ("maaf mengganggu" and "Sekali lagi mohon maaf"). A tighter version reads more confident and less anxious, e.g. "...akan saya bayar paling lambat tanggal [X]."
2. **No sign-off or greeting by time of day.** A short "Salam, [nama]" (or the unit number) and an optional "Selamat pagi/siang" are normal in a landlord chat. The landlord may not have the tenant saved by name.
3. **Too much handover for a four-line ask.** "What I assumed" is useful. "What is left for you: it's ready for you to send. I haven't sent anything." is boilerplate here. One line would do.

## S2: Memo to branch heads on cold-chain logging (standard, boss)

| Fin | Effort | Acc | Comp | Plain | NoBaby | Total |
|---|---|---|---|---|---|---|
| 4 | 4 | 4 | 5 | 4 | 4 | **25 / 30: Pass** |

A thorough, usable memo: reading times, what to record, the hold procedure, record keeping and a deadline for branch heads to confirm. Its strongest move is to flag that twice a day may be below the BPOM CDOB minimum, rather than just writing what was asked. The regulation exists and the dates are right (Fri 1 Jan 2027, Wed 23 Dec 2026).

Top 3 weaknesses:
1. **It changes the boss's instruction and makes the changed version the default.** The boss asked for twice a day and gets a three-times-a-day memo, plus edit instructions to go back. Since the person must decide anyway, give both ready-to-send versions, the one asked for and a compliant one, with the one-line reason. Then they can copy either without editing. The exact clause ("point 3.21, at least 3 times a day") rests on a document I could not open. Quote the clause's own words so the boss can trust the change.
2. **The wrong language for the readers, offered rather than done.** The memo goes to branch heads at an Indonesian distributor, but it is written only in English, with "I can also give you this memo in Bahasa Indonesia" at the end. For a ready-to-send internal memo, include the Indonesian version (or a bilingual one) instead of offering it.
3. **Placeholders where a sensible default would do, and a lot of meta-text.** "[time, e.g. 17:00]" could simply be 17:00, flagged as assumed. The memo is wrapped in a long preface and five notes after it (details I couldn't know, twice-a-day edit, assumptions, couldn't confirm, what's left). Fold them into one short "Before you send" box of three or four bullets.

## S3: Which products are slipping (standard, boss, with data)

| Fin | Effort | Acc | Comp | Plain | NoBaby | Total |
|---|---|---|---|---|---|---|
| 5 | 5 | 4 | 4 | 5 | 5 | **28 / 30: Pass** |

The answer comes first. The numbers are verified and correct, there is a clean table and a sensible priority order, and it catches real data problems: insulin's September 0, and December looking complete on 15 December. It also saves a well-built xlsx with a Notes tab. This is the strongest output of the five.

Top 3 weaknesses:
1. **A guess is made to look like a finding.** The answer says ibuprofen buyers switched to paracetamol because of dengue, citing WHO. The data only shows the two totals are flat. The ORS jump could just as well be diarrhoea, and nothing in the file shows dengue. Citing WHO makes a hypothesis read as proven, and the advice to "cut ibuprofen orders" rests on it. Label it as a hypothesis and give the one check that would confirm it (same customers buying more paracetamol).
2. **"What to do" is almost all "investigate".** Four of the five actions are data pulls, with no owner and no rough value at stake. A boss also wants one or two things to do now, e.g. protect Vitamin C at the top accounts this month, or check Hep B cold-chain capacity before the next tender. A rough rupiah ranking using typical market prices, clearly caveated, would show where the money is.
3. **Ambiguous wording, and a static spreadsheet.** "It lost 2,200 tubes a month since July" reads as 2,200 lost every month. Say "sells 2,200 fewer tubes a month than in July". The xlsx holds hard-typed values, not formulas, so the boss can't paste in January and have the changes update. There is also no chart; a small trend line per product is what a boss would forward.

## D2: 4-day Yogyakarta family trip (deep, relative)

| Fin | Effort | Acc | Comp | Plain | NoBaby | Total |
|---|---|---|---|---|---|---|
| 5 | 5 | 3 | 4 | 4 | 4 | **25 / 30: Pass** |

A complete, bookable plan: day by day, an itemised budget that adds up (7.8 juta checked), a booking calendar with correct 45-day dates, backup plans and dated sources. Train times and fare are verified. The weak spot is the headline claim "it fits the budget", which rests on optimistic numbers.

Top 3 weaknesses:
1. **"It fits" is fragile.** The headline relies on food at Rp 250,000 a day for four people (about Rp 21,000 per person per meal, three meals, including lunch at Borobudur), a Rp 600,000-a-night family room in peak school-holiday season, and a car-plus-driver price the answer admits is unconfirmed. That leaves only Rp 200,000 spare, with the driver's meal and tip not costed. Give a low/likely/high range for the uncertain items, and say plainly that the likely case is around or over 8 juta unless hotel breakfast is included. A real buffer of about 10% is normal.
2. **Arithmetic slip in an option.** "Gembira Loka instead of Taman Pintar ... would push the total to about Rp 8.1 juta." Replacing Taman Pintar (150k) with the zoo (280k) gives about Rp 7.93 juta, still under budget. The wrong figure may steer the family away from an option they can afford. Every number, alternatives included, needs rechecking.
3. **Unflagged risks on key days.** Day 2 is a Monday at Borobudur. Monday was a maintenance day (school groups only) until mid-2025, and the change to every day was called a trial, so the plan should say "check Monday climbing is still open when booking" and name Tuesday as the fallback. It also never says whether the hotel price includes breakfast, which swings the food budget. The output is long: 13 raw source links and a dense booking table. The closing offer of a printable checklist could simply be done.

---

## Patterns across cases (fixes for the plugin's general instructions)

1. **Trailing offers instead of doing the small extra.** Q1 ("Want me to turn this into a cheat sheet?"), S2 ("I can also give you this memo in Bahasa Indonesia") and D2 ("I can turn this into a printable checklist") all end by offering cheap work the person would plainly want. Suggested rule: *if a follow-up is small and clearly useful, do it and include it; only end with an offer when it needs something from the person (new data, a choice). Never end on "Want me to...".*
2. **Handover boilerplate that doesn't scale with the ask.** Every output carries "What I assumed / What I could not confirm / What is left for you / I haven't sent anything", even a four-line WhatsApp message. Suggested rule: *for quick asks, one line of assumptions at most; for standard and deep asks, one "Before you use this" box of no more than four bullets. Drop any line that only says nothing was sent.*
3. **Facts not checked against the newest rule or source.** Q1 cites Permenkes 14/2021 but describes apotek ownership by the superseded 2017 rule. D2 relies on a Borobudur Monday policy that was a 2025 trial, without flagging it. Suggested rule: *when a law or policy has been amended or replaced, check each stated fact against the latest version; when a fact the plan depends on comes from a trial, temporary rule or old article, flag it with what to check and when.*
4. **Numbers outside the main table go unchecked.** The main totals were right in D2 and S3, but an alternative's total (D2's Gembira Loka figure) was wrong. Suggested rule: *recompute every number in the reply, including options, savings and "what if" lines, before finishing.*
5. **Estimates given as single points, so the headline is over-confident.** D2's "fits the budget" rests on low single estimates with no range, and S3 gives no sense of money at stake. Suggested rule: *for any budget or forecast, give low/likely/high for uncertain items, base the headline on the likely case, and keep a stated buffer (about 10%). Where only units are given, offer a rough value ranking with typical prices, clearly caveated, rather than none.*
6. **Hypotheses presented with authoritative citations.** In S3, a WHO citation makes the dengue guess look proven, and a recommendation rests on it. Suggested rule: *keep cited facts and your own inferences visibly separate; mark guesses as "likely" and give the one check that would confirm them; don't base an action on an unconfirmed guess without saying so.*
7. **Deliverables for third parties not written for those readers.** S2's memo for Indonesian branch heads is English-only. Suggested rule: *write the person's own reply in their language, but write any document meant for other readers in the language those readers use (or bilingual), without being asked.*
8. **Placeholders where a default would do, and instruction changes left as edit notes.** S2 leaves the reporting cut-off as a bracket, and makes the person edit text to get back to what they asked. Suggested rule: *fill a reasonable default and mark it as assumed; when you disagree with an explicit instruction, give both ready-to-use versions (as asked, and recommended) with a one-line reason, rather than one version plus editing instructions.*
