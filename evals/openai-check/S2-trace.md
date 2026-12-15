# S2 trace: memo to branch heads on cold-chain temperature logging (OpenAI build, ChatGPT chat, no subagents)

## Skill and size
- **Skill triggered:** `write` ("draft a memo to the team..." matches its description exactly). `do` also matches broadly and says a more specific skill's settings "add to these", so `do`'s rules were applied where `write` was silent.
- **Size:** Standard (write: "Standard for a letter, memo, announcement"). Chat answer 248 words, memo plus log about 620 words.
- **Helpers:** no subagents, so the "Helpers on OpenAI" fallback was followed: research done myself, then a separate critic pass and fact-checker pass done myself.
- **Shape:** write's "Instructions to staff" setting (numbered steps, who/when/how often, what to do if wrong, printable log, one page) plus the rule-clash setting (warning first, compliant version, one line on reverting).

## Research (6 searches, 10 page-open attempts, 4 of them successful)
1. `Pedoman Teknis CDOB rantai dingin pencatatan suhu kali sehari`
2. `Peraturan BPOM CDOB terbaru 2024 2025 ...` found **PerBPOM 20/2025**, which replaces 9/2019.
3. `"Peraturan BPOM Nomor 20 Tahun 2025" CDOB suhu ...`
4. `peraturan bpom no 20 tahun 2025 pdf peraturan.go.id`
5. `"3 (tiga) kali sehari" suhu CDOB ...`
6. `PerBPOM 20/2025 CDOB ... ketentuan peralihan` (extended) found the official PDF on sertifikasicdob.pom.go.id.
- Opened: BPOM press release (worked: set 24 June 2025, promulgated 3 July 2025, replaces 9/2019); peraturan.bpk.go.id details page for 20/2025 (failed twice); official PDF on sertifikasicdob.pom.go.id (failed with WebFetch; curl blocked by the proxy, 403); distribusifarmasi.web.id (robots failure); farmasetika.com article (body truncated); Unpad Farmasetika article (no frequency); **PerBPOM 9/2019 full text on BPK** (worked: Aneks II no. 22 "minimal dimonitor 3 (tiga) kali sehari setiap pagi, siang dan sore"); **Studocu copy of 20/2025** (worked: Lampiran Bab I C "minimal 3 (tiga) kali sehari" and "untuk produk rantai dingin, pemantauan harus dilakukan terus menerus secara elektronik (data logger)"; Pasal 8 revokes 9/2019, Pasal 9 in force on promulgation, no transition article seen).
- **Key finding:** the boss's "twice a day" is below the BPOM minimum of three a day, so the rule-clash path applied. The plugin's own `write` skill uses almost this exact case as its example ("the boss asks for 2 checks a day and the regulation requires 3").
- **Weak spot:** the current rule's wording comes from a student-upload site (Studocu), not an official mirror. Flagged as not confirmed in the reply. The CCP-specific annex of 20/2025 (excursion handling) was not readable.

## Self-review (critic and fact-checker done myself)
- First draft chat answer was 307 words, over the 250 limit; trimmed to 248.
- Every QA-side extra (monthly copy to QA on the 5th, receipt-time excursions, frozen-label products) is marked "Tambahan dari saya".
- Quotes were used only where the extracted page text showed the words. The excursion steps (quarantine, QA decides) are paraphrased good practice, not quoted.

## Problems in the OpenAI version's instructions
1. **The helper files may not be reachable in ChatGPT.** Every skill says the helper instructions are in `helpers/*.md` "at the top of this plugin's folder" and tells a no-subagent assistant to "follow its instructions as closely as you can". A ChatGPT chat skill most likely sees only its own SKILL.md (and maybe its own folder), not files elsewhere in the plugin. The fallback never says what to do if those files can't be opened. `write` partly covers for this with its inline step 4 review list, but the researcher's search method and the critic's and fact-checker's return formats are lost.
2. **`do` points to files that other skills can't see.** `do` relies on `references/effort-levels.md`, `deliverables.md` and `quality-bar.md`, which live only under `skills/do/`. When `write` triggers, the "instruction memo" shape in `deliverables.md` is not reachable. This worked here only because `write` repeats a short version of it.
3. **Which skill wins is unclear.** `do`'s description claims "make ... write ..." requests and says a specific skill's settings "add to these", but `write` calls itself "self-contained". In ChatGPT both may be offered, and nothing says whether to load one or both.
4. **Conflicting rules on offering the person's original version.** `write` says to add "one line on what to change if they still prefer their version". `do` says such a route must be "complete (every line that must change), or leave it out". A complete route for this memo touches three places (step 1, the log column, the "Mengapa" paragraph), which barely fits in one line. Neither file says whether to offer a non-compliant route at all when the rule is a legal minimum.
5. **Translation length differs.** `write` asks for a "2 to 3 line translation", while `do` asks for "a short translation or summary" and its example says "an English summary is below". These are close but not the same.
6. **Claude-only leftovers:**
   - `skills/do/references/effort-levels.md` says "These rules follow how Anthropic's own research system scales work". This is harmless but is Claude-branding in the OpenAI build.
   - `README.md` says it was built from `plugins/done-for-you` by `scripts/build_openai.py`, which are not shipped.
7. **Canvas instruction is vague.** "In plain chat, long documents go in a canvas if available" applies only above about 600 words for Standard (per `do`). This memo is about 620 words with the log, right at the edge. I kept it inline because the chat answer and memo belong together, but the threshold sits only in `do`, not in `write`.
8. **Possibly unverifiable model name.** The helpers are pinned to `gpt-6-luna` with `model_reasoning_effort = "medium"`. I could not check whether that model exists. If it doesn't, Codex spawning by model name will fail, and no fallback model is given. This does not matter in ChatGPT.
9. **No research fallback when official sites are blocked.** `do` says to use "the official text mirrored on a reputable legal database" when official sites fail. Here the only readable copy was on Studocu, which is not one. Nothing says whether to use it, flagged, or to state the rule as not confirmed. I used it and flagged it.
10. **Help skill mentions Codex `$` syntax.** This is correct for Codex, but in ChatGPT the person can't invoke skills that way. This is minor and did not affect S2.

No instruction in the OpenAI build assumed Claude-only tools (no Task/Agent tool names, no `.claude` paths). The subagent fallback itself is clear.
