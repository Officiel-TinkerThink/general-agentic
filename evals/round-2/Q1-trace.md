# Q1 trace

- **Skill used:** done-for-you:do (a plain question/definition; no more specific skill fits: research defaults to Standard reports, write/check/decide don't apply).
- **Size:** Quick, forced by the person's word "quick" and matching the Quick signals ("explain a term").
- **Searches:** 2 web searches + 3 page fetches (1 failed: jdih.kemkes.go.id PDF; used peraturan.go.id copy instead). Read PP 51/2009 Art. 1/21 and Permenkes 1148/2011 Art. 1, 14, 17, 18.
- **Review fixes (self-check):**
  - Source line originally said "core points unchanged as far as I could check" about later amendments; I had not actually read the 2014/2017 amendments, so changed to "I checked the original text, not the amendments" (honesty fix).
  - Defined puskesmas, toko obat, obat keras on first use; kept to 223 words (< 250).
  - Added the obvious extra (a 4-line Bahasa Indonesia version for the sales guy) per "do the obvious extra" and "write in the language of the people who will use it".

## Where the plugin was unclear / led me wrong
1. **"Rules: check the newest version (search for amendments)" vs Quick's 1-3 searches.** For a Quick legal-definition question the amendment check would eat the whole search budget. The plugin doesn't say which wins. I stayed within budget and disclosed the gap; a line like "Quick: if you can't check amendments within budget, say so in the source line" would settle it.
2. **Search budget unit is ambiguous.** "1 to 3 searches, open the best source" - does a WebFetch count as a search? I did 2 searches + 3 fetches (one failed). Say "1-3 searches and up to 2 page reads".
3. **Quick "no headings" vs the obvious-extra translation.** The staff-language extra pushes a Quick answer toward its 250-word cap and needs some visual separation; unclear whether a labeled blockquote counts as a "heading". Suggest: extras in Quick must fit within the word cap and use no headings.
4. **"Write it in the language of the people who will use it"** is ambiguous here: the asker wrote English (answer him in English), but the end user is the Indonesian sales guy. I answered in English and added Bahasa as the extra; the skill could say explicitly "reply in the asker's language; add the readers' language as the extra".
5. **Sources format in Quick:** Step 4 says "in chat, name the source in a few words with its link", and Quick allows "at most one or two short lines for a source". With two laws I needed inline article cites plus one source line; fine, but the rule could say inline article cites don't count against the 1-2 lines.
6. **Trigger overlap:** the `do` description says it covers "a question whose answer depends on current facts such as rules", while `research` says "get the facts on something" with Standard default. A Claude could plausibly pick `research` and over-produce a report for a "quick" question; the person's "quick" overrides size, but research's deliverable shape (exec summary, findings...) would still push structure. Suggest research's description exclude single-definition questions.
