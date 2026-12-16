# Done For You

**Ask Claude or ChatGPT for something in plain words. Get back the finished thing, already checked.**

Done For You is a free add-on (a "plugin") for Claude, with a version for ChatGPT and Codex. It is made for people who are not technical and who are tired of a chatbot that only chats. Instead of giving you tips on how to write the letter, it writes the letter. Instead of listing things to consider, it compares the options and tells you which one to pick and why.

Behind the scenes, Claude works like a small team:
- it decides how big your job is (a quick answer, a few pages, or a full report),
- researchers look things up on the web and bring back sources,
- a critic reads the draft as you would and points out gaps,
- a fact-checker checks the names, numbers, dates and rules,
- Claude fixes what they found, then hands you the result with a short answer on top.

For real work, like a report for your boss or board, it runs a full team led by a lead
(an "orchestrator"): researchers, a writer, a critic and a reviewer. There is no fixed
script. At each point the lead decides what the job needs next: more research, working
out the numbers, a new draft, another review, or more research where the review found a
gap. It stops when the critic and the reviewer are both satisfied, or when it has used the
number of review rounds you allowed. You get one finished report with an executive summary
on top.

It never sends, buys, books, signs or submits anything for you. It prepares it, and you decide.

---

## How to install it

You only do this once. Pick the one that matches how you use Claude.

### In the Claude app or claude.ai (Cowork or chat)
1. Open **Customize**, then **Plugins**.
2. Choose **Add marketplace** and type: `Officiel-TinkerThink/general-agentic`
3. Find **Done For You** in the list and turn it on.

If your organisation does not allow adding marketplaces, ask the person who set it up for you to send you the file `done-for-you.zip`, then choose **Add > Upload plugin** and pick that file.

*Menu names can differ slightly between versions of the app.*

### In Claude Code (for whoever sets it up)
```
claude plugin marketplace add Officiel-TinkerThink/general-agentic
claude plugin install done-for-you@everyday-ai-plugins
```

### In ChatGPT or Codex (OpenAI)
The same plugin also comes in an OpenAI version, with the helpers running on OpenAI's GPT-6 Luna model.

- **Codex (command line):** run these two lines once:
  ```
  codex plugin marketplace add Officiel-TinkerThink/general-agentic
  codex plugin add done-for-you@everyday-ai-plugins
  ```
- **ChatGPT desktop app or Codex app:** add the marketplace `Officiel-TinkerThink/general-agentic` (or run the first line above), restart the app, open the **Plugins Directory**, choose **Everyday AI Plugins** and install **Done For You**.
- **ChatGPT for a company workspace:** an admin can import it under **Admin > Plugins** from this GitHub repo.
- **Optional, Codex only:** copy the five files in `openai/done-for-you/codex-agents/` into your `~/.codex/agents/` folder. This gives the helpers fixed names. Without it, the plugin still starts the same helpers on GPT-6 Luna by itself.

In a plain ChatGPT chat there are no helpers, so ChatGPT does the research and the checking itself, step by step, like a plain Claude chat does.

**To pick the job yourself:** in Codex type `$report` (or `$do`, `$write`, and so on); in ChatGPT type `@` and pick Done For You. Codex shows the model only the skill names, not their descriptions, so naming the job makes sure the right one runs.

**Give it a folder it can write to:** in Codex, open a folder you trust, so it can save the work and the final report there. Turn on live web search (`web_search = "live"` in `~/.codex/config.toml`) for the freshest sources.

*Tested on 16 Dec 2026 with the real Codex CLI (0.178): it installs from GitHub, shows all nine skills, and GPT-6 Luna is in its model list (`python3 scripts/check_openai.py` repeats these checks). Jobs have not yet been run on GPT models; `python3 evals/openai/run_codex_evals.py` runs the five manager test jobs once you are signed in to Codex.*

### Good to know
- In **Cowork** and **Claude Code**, Claude can use the full team (researchers, critic, fact-checker) and save Word, Excel and PowerPoint files to your folder.
- In a **plain chat** on claude.ai, the team helpers are not available, so Claude does the research and the checking itself, step by step. The results are still checked; they just take one pass at a time. In our tests the plain-chat results passed too.

---

## How to use it

Just ask, the way you would ask a capable assistant. You do not need special words. Claude picks the right helper by itself.

If you want to choose, type one of these at the start of your message:

| Type | For | Example |
|---|---|---|
| `/do` | Anything | `/do turn these meeting notes into an action list with names and dates` |
| `/report` | A finished report for your boss, CEO or board, done by the full team | `/report BPOM changed the CDOB rules. What does this mean for our 12 branches: what we must change, cost, time, and what to do first. Report for the CEO.` |
| `/write` | Emails, letters, memos, messages | `/write a polite WhatsApp to my landlord that rent will be 3 days late` |
| `/research` | Finding out the facts on something | `/research the rules for selling medicines online in Indonesia. Take your time.` |
| `/decide` | Choosing between options | `/decide which laptop under 10 million rupiah is best for my son's school work` |
| `/plan` | Trips, events, projects | `/plan a 4-day family trip to Yogyakarta in late June, budget 8 million` |
| `/check` | Looking over something before you send, sign or believe it | `/check is this WhatsApp message from "the bank" a scam?` |
| `/analyze-data` | Making sense of a spreadsheet | `/analyze-data here is our sales file, which products are slipping?` |
| `/help` | A short reminder of all this | `/help` |

(In some apps the commands appear as `/done-for-you:write` and so on. Both work.)

### Tell it how much effort you want
- Say **"quick"** for a fast, short answer.
- Say **"take your time"** or **"be thorough"** for a full, researched report.
- Say nothing and it chooses for you.

### Tell it how much checking you want (reports)
- Say nothing: the report is reviewed **up to 3 times**.
- Say a number: **"review it 5 times"** means up to 5 rounds of review. It stops earlier
  only if the critic and the reviewer both pass it. Say **"all 5 rounds"** to always run
  every round.
- Say **"keep reviewing until it's done"** (or "until it's perfect", "no limit"): it keeps
  going until both pass, with a safety limit of 10 rounds so it can never run forever.
- The short answer at the end always tells you which setting it used and how many rounds
  ran.

### What you get back
- **Small jobs:** just the answer or the piece of writing, ready to use.
- **Bigger jobs:** a short answer first (what to do, what it assumed, anything it could not confirm), then the full document. In Cowork it saves the document as a file.
- **Reports:** a Word file (or a clean document) of about 6 to 10 pages: an executive
  summary on one page with the recommendation, key numbers, cost or impact as a range,
  the decision needed and by when; then the options compared, the analysis, the plan,
  the risks, what it could not confirm, and numbered sources.

---

## Examples from our tests

These are real requests we tested it on, with what came back.

- **"Write a memo to all branch heads: cold-chain products must be temperature-logged twice a day."** It wrote the memo in Indonesian for the branch heads, with a printable log sheet, and warned first that the current BPOM rule (Peraturan BPOM 20/2025) asks for at least three checks a day, so it set the memo to three.
- **"My parents are 65 and 68 and only have BPJS. Should we add private health insurance? Which one?"** One recommended plan, why, the catches, a rough yearly cost labelled as an estimate, and a list of questions in Indonesian to ask the insurance agent.
- **"Here is our sales file. Which products are slipping and what should we do?"** Four products slipping, by how much, what to do about each with a suggested owner and date, and a note that December is not finished yet so it was left out.
- **"Our warehouses still run on spreadsheets. Recommend a warehouse management system for 12 warehouses; we must track batch and expiry and meet CDOB. Have it reviewed 5 times."** A 3,000-word report comparing real options on the same terms, with costs in rupiah built from sourced prices and stated assumptions, a phased rollout, and a staged budget ask. In review round 4 the reviewer caught an out-of-date exchange rate, so the lead re-ran the costs before finishing.
- **"BPOM changed the CDOB rules. What does this mean for our 12 branches? Report for the CEO."** The lead researched the new rule four times before writing (the rule, fees, costs, certificate validity), then a per-branch cost range, a first-90-days plan and what the CEO needs to approve.
- **"Plan a 4-day family trip to Yogyakarta, budget 8 million rupiah."** A day-by-day plan with trains, tickets, a cost table that stays within budget with some money spare, the dates to book, and backups for days when places are closed.

---

## What it will not do
- Send, buy, book, pay, sign or submit anything. It gets it ready and tells you what is left for you.
- Make up sources or numbers. When it cannot confirm something, it says so.
- Replace a doctor, lawyer or accountant. For health, legal, tax and money questions it gives clear information and says when a professional should confirm.

---

## For the person maintaining this
- Claude plugin files: `plugins/done-for-you/` (skills in `skills/`, helpers in `agents/`, on the newest Haiku).
- OpenAI version: `openai/done-for-you/`, built from the Claude version. After any change to the Claude version, run `python3 scripts/build_openai.py`. To move the helpers to a newer Luna model, change `LUNA_MODEL` at the top of that script and run it again.
- Upload files: `dist/done-for-you.zip` (Claude) and `dist/done-for-you-openai.zip` (OpenAI).
- How it was designed and the research behind it: `docs/RESEARCH-NOTES.md`.
- Test cases, scoring rubric and results of every round: `evals/` (start with `evals/log.md`; the manager-report tests are in `evals/manager/`, see `evals/manager/log.md`).
- How the team job works: `plugins/done-for-you/skills/report/references/team-playbook.md` (copied into `do`, `research` and `decide`; keep the copies the same). The review default (3) and safety cap (10) are set there.
- Check the plugin after any change: `claude plugin validate ./plugins/done-for-you`
