# Q2 trace: WhatsApp to landlord (rent 3 days late)

## Skill chosen and why
`done-for-you:write`. Its description matches directly ("Writes a finished, ready-to-use piece of writing such as an email, letter, memo ... Use when someone asks to write, draft ..."), and the message starts with "write a whatsapp message". `do` also claims "write" in its description ("Use whenever someone asks Claude to make, research, write ..."), so both compete; `write` is more specific, so it wins. `write` then points back to `do` for the method and the quality bar, so I also read `do/SKILL.md`, `references/effort-levels.md`, `references/quality-bar.md` and `references/deliverables.md` (Email or message shape).

## Size chosen
Quick. The write skill says "Quick for a short email, message or rewrite", and effort-levels.md lists "a short email or message" as a Quick signal. No critic or fact-checker (none needed at Quick, and sub-agents aren't available anyway). One self-check pass.

## Web searches
0. No rules, prices, or outside facts. The only "date" is the user's own (3 days late), which can't be looked up.

## Questions I would have asked
None. The due date and payment method are unknown, but a wrong guess wouldn't ruin the result. I wrote around them ("3 days after the usual due date", "membayar" rather than "transfer") and stated that assumption in one line, as the skill says.

## What the self-review caught (one pass against quality-bar.md and deliverables.md)
- The first draft said the delay twice ("terlambat 3 hari dari tanggal biasanya" plus "paling lambat 3 hari setelah tanggal jatuh tempo"). I merged them so the exact commitment appears once.
- The first draft said "transfer". I changed it to "membayar" because I don't know how they pay rent.
- I considered "kemungkinan akan terlambat" (probably late) but kept "akan terlambat" (will be late), since the user said it *will* be 3 days late and hedging would read as uncertain to the landlord.
- I avoided "Assalamualaikum" and a time-of-day greeting ("selamat pagi/siang"). The first assumes religion and the second depends on when they send it. I used "Permisi, Pak Hendra" because it's neutral and polite.
- No [brackets] were needed. The reply is in English (the user's language) and the message is in Indonesian (as asked), with "Bapak" register throughout.
- Nothing was sent. The handover says it's ready to send.

## Where the skill instructions were unclear, contradictory, or unhelpful
1. **write vs do overlap.** `do`'s description says "Use whenever someone asks Claude to ... write ...". That competes head-on with `write` for every writing request, so selection depends on Claude preferring the more specific skill. Suggest narrowing `do` to "when no more specific Done For You skill fits".
2. **write's method assumes Standard/Deep.** Steps 2-4 of "The method" (researchers, critic, fact-checker, "Sources on every important fact") all read as defaults. For a Quick message the only guidance is in the Settings bullets and effort-levels.md. A reader skimming the method could over-engineer a 4-sentence WhatsApp. One line would fix it: "Quick: skip to steps 3 and 5 with one self-check."
3. **The "Facts" bullet over-triggers.** "If the piece mentions rules, prices, dates or claims, research and check them." This message mentions a date and a claim (salary delayed), but both are the user's own facts. The skill should say "outside facts", not any date or claim.
4. **"Sources on every important fact" / quality-bar "every important fact ... has a source"** don't fit a personal message. They read oddly for this kind of job, though they're harmless if read sensibly.
5. **No guidance when the output language differs from the user's.** The quality bar says to match the person's language ("if they wrote in Indonesian, answer in Indonesian"). Here the user wrote in English but wants an Indonesian message. Which language the surrounding reply should be in, and whether to include a translation, is unaddressed. I wrote the reply in English and added a short English version so they know exactly what they're sending. That isn't in the allowed handover items (result / assumed / not confirmed / left for you / one offer), but it's clearly useful to a non-Indonesian speaker. Suggest adding: "If the piece is in a language other than the one they wrote in, add a one-paragraph translation."
6. **deliverables.md "The point in the first sentence"** clashes with Indonesian WhatsApp etiquette, where a short polite opener ("Permisi, Pak ... maaf mengganggu") comes first. I put the point in the first real sentence after the greeting. A note on cultural norms for greetings would help.
7. **The handover template feels heavy for Quick.** "What I assumed / could not confirm / left for you / one offer" is fine, but "What is left for you: send it" is close to stating the obvious on a WhatsApp draft. The write skill mandates it ("Say it is ready for them to send"), so I kept it to one line.
8. **Minor:** the write skill's Format bullet says "For email include a subject line". A WhatsApp message obviously gets none. Clear enough, but "message" isn't covered explicitly.
