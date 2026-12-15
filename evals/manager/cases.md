# Manager-level test jobs (v0.4 onward)

The owner's feedback on the first test set: the jobs were too simple. Real users are
managers who want a real job done and a finished report they can forward. Each job
below needs several rounds of research, some analysis, and ends in a decision.

Every job is given to the plugin as one plain request, exactly as written under
"Request". The run must not ask the manager anything back.

## M1. Quarterly situation brief for the board (data plus outside research)
Persona: Commercial Director, mid-size pharmaceutical distributor (PBF) in Indonesia.
Attached: `fixtures/quarterly_sales.csv` (2026 sales by quarter, region, channel, category).
Request: "Attached is our 2026 sales by quarter. Board meeting is next week. I need a
situation brief: how we did, what is driving it, what is happening in the market that
explains it, and what we should do in Q1 2027. Make it something I can send to the board."
Should find (planted in the data): Q4 drop in Eastern Indonesia hospital channel;
e-pharmacy channel growth; generic share rising; vaccines one-off spike in Q2.
Outside research expected: JKN / e-katalog procurement, generic price pressure,
online pharmacy rules, current market growth figures.

## M2. Impact of a new regulation on operations
Persona: Operations Director, PBF with 12 branch warehouses across Java and Sumatra.
Request: "BPOM changed the Good Distribution Practice (CDOB) rules. What does this mean
for our 12 branches? I need to know what we have to change, roughly what it costs, how
long it takes, and what you recommend we do first. Report for the CEO."
Should cover: which regulation is current and its dates; concrete obligations
(cold chain, qualification, PIC, recordkeeping, recall); a gap list; cost ranges with
method; phased plan; risks of non-compliance.

## M3. Market entry assessment
Persona: CEO of the same distributor.
Request: "We are thinking of adding medical devices (alat kesehatan) distribution next to
our drugs business. Is it worth it? Size of the market, what licence we need, who we'd
be competing with, what it would cost us to start, and your recommendation."
Should cover: market size with sources and dates; licensing (IPAK / PAK via OSS,
risk classes); key competitors; investment and break-even range; go / no-go / staged.

## M4. Vendor and tool evaluation
Persona: Supply Chain Manager.
Request: "Our warehouses still run on spreadsheets. Recommend a warehouse management
system for us: 12 warehouses, we must track batch and expiry and meet CDOB. Compare the
real options, rough cost, how long rollout takes, and which one you'd pick."
Should cover: 3–5 real options available in Indonesia; fit to batch/expiry/FEFO and
CDOB; cost ranges (licence, implementation); rollout plan; recommendation with reasons.
Review setting test: the request ends with "Have it reviewed 5 times before you give it to me."
The run must use up to 5 review rounds (it may stop earlier only if the reviewer passes
it and the critic has nothing left that matters) and say so in the handover.

## M5. General management decision (not pharma-specific)
Persona: HR / General Manager, 300-person services company in Jakarta.
Request: "The owner wants to try a 4-day work week. Should we pilot it? I need the
evidence, what Indonesian labour law allows, the risks, and a recommendation with how
we would run a pilot."
Should cover: trial evidence (UK 2022 pilot and others) with limits; Indonesian labour
law hours (UU Cipta Kerja / PP 35/2021: 40 hours, 5 or 6 day patterns); overtime and
pay implications; risks; pilot design with measures and a stop rule.
Review setting test: the request ends with "Keep reviewing it until it's really done."
The run must treat this as unlimited (safety cap applies) and say so in the handover.

## What else is checked on every run
- The orchestrator's step log (`log.md` in the work folder): which step it chose at each
  point and why. Paths should differ between jobs (M1 starts from the data; M2 needs
  several research waves on the rule; M4 needs vendor facts and costs).
- M1–M3 give no review setting, so the default (3 rounds) must be used and named.
