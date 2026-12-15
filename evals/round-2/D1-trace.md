# D1 trace

- **Skill used:** `research` (most specific match: "Research the rules ... tell me what our company needs to do"), with `do` as the base method and its references (effort-levels, deliverables "Compliance checklist", quality-bar).
- **Size:** Deep ("take your time" + a regulation question about what it means for the business). Chat answer about 250 words; deliverable about 2,000 words before sources. Saved as Word (python-docx) plus a Markdown copy in D1-files/.
- **Searches:** 13 web searches and 23 page fetches. 8 fetches failed (peraturan.go.id robots errors, pasal.id, BPK details for BPOM 30/2025, farmalkes JDIH under maintenance, BPOM annual report). Sub-questions: newest rules, what a PBF may do online and to whom, licences for the channel, operating duties, penalties, the common cases (WhatsApp orders, marketplaces, third-party B2B apps). My "second wave" was a gap pass on PSEF Distribusi, BPOM 30/2025, CDOB 2025 and buyer types.
- **Key findings that a stale answer would miss:** BPOM 8/2020 has been replaced by BPOM 14/2024, which BPOM 30/2025 amended (in force 3 Nov 2025). CDOB is now BPOM 20/2025. Permenkes 11/2025 replaced Permenkes 14/2021 and 26/2018 and created a "tanda daftar PSEF distribusi". BPOM 5/2026 covers drug stores and retail.

## Review fixes (self-review, no sub-agents)
1. Changed "two consultancy guides say yes" on PSEF Distribusi to "one". Farmalite said the question was unclear; only Prolegal said yes.
2. The BPOM penalty quote was stitched together from fragments into one fake "verbatim" string. Re-quoted each phrase on its own.
3. I had told the boss that drug stores and minimarkets could buy online if limited to OTC. BPOM 14/2024 Art. 9(3) names only manufacturers, PBFs and health facilities as buyers. Changed the advice to "keep them off the online channel until Balai POM confirms", added it to the unclear points, and fixed it in the Indonesian summary too.
4. Fixed the wording of which Permenkes were revoked (26/2018 fully; 14/2021 only in part).
5. Word numbering in the .docx ran on across lists, so the source numbers would not match the [n] references. Rendered numbered lines as plain paragraphs.
6. Trimmed the chat answer from 266 to about 250 words.

## Where the plugin was unclear, conflicting or led me wrong
- **Plain chat vs saving a file:** `do` says Deep means "Save as a file", while Step 4 says "In a plain chat, put a document in an artifact if available, otherwise in the reply". The run prompt resolved it here, but in a real plain chat the skill should say which wins for Deep jobs.
- **"Quote the key obligations word for word" vs the tools:** WebFetch summarises and caps quotes at about 125 characters, so long articles cannot be quoted in full. The method invites stitched "quotes" (I made one and had to fix it). The skill should say: quote short exact phrases, and paraphrase the rest, clearly marked.
- **Official sources often unreachable** (peraturan.go.id robots errors, farmalkes JDIH under maintenance). The skill gives no fallback order: official PDF, then BPK database, then consultancy summaries. It also doesn't say how to label a fact that comes only from a secondary source. I improvised with "secondary source" notes.
- **Language rule is ambiguous for a mixed audience:** the boss wrote in English, but the people who will act on it (the APJ and compliance staff) work in Indonesian, and the rules are in Indonesian. "Write it in the language of the people who will use it" doesn't say which. I wrote in English, gave rule quotes in Indonesian with English glosses, and added a short Indonesian summary as the "obvious extra". That costs words against the 2,500 limit; the skill could say whether appendices count.
- **Second wave without sub-agents:** "send one more round of at most 2 researchers" has no plain-chat equivalent, such as a cap on extra searches. Easy to over- or under-do.
- **Compliance checklist "status" column:** the template asks for done / to do / check, but the assistant cannot know the company's status. The skill should say to give a best guess and have the owner fill it in (I did this). Otherwise the column looks authoritative.
- **Size of the obligations table vs the phone rule:** a 4-column table with 15 rows and article references reads poorly on a phone. The "at most 4 short columns" rule is met, but "short cells" is hard to keep for legal citations.
- **Chat answer limit:** with 5 required parts (answer, next steps, assumptions, not confirmed, left for you) plus the file name and an offer, 250 words is tight for a regulation topic. That's workable, but the "not confirmed" line had to be compressed.
