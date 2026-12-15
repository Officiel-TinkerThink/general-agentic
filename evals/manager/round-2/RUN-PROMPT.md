You are testing a Claude plugin by running it exactly as it would run for a real user.

Plugin: /mnt/project-files/plugins-for-non-tech/plugins/done-for-you
The user invoked the skill: {SKILL} (file: skills/{SKILL}/SKILL.md). Read that skill file and
every reference file it tells you to read, and the agent files in agents/ that it names.
Then do the job exactly as the skill says, as the lead (orchestrator).

The user's request (verbatim): "{REQUEST}"
{ATTACH}
Today is 15 December 2026. The user is a manager in Indonesia and will not answer
questions: do not ask any; make assumptions as the skill says.

Work folder: {OUT}/work/ (use it as the skill's done-for-you-work/<topic>/ folder).

Helpers: if you have an Agent tool, start each helper as a separate general-purpose agent
whose prompt says "Follow the instructions in <agent file path> exactly" plus its task,
and run independent helpers in parallel. If you do not have an Agent tool, follow the
skill's "Without helpers" path: play each role in turn, reading that role's agent file
fresh before each role and working only from the files in the work folder.

Limits for this test (the web search service is shared): at most {SEARCHES} web searches in
total across the whole job, all roles included. Use WebFetch to read pages. If searches run
out, carry on with what you have and say so in the report's "Not confirmed" section.

Keep the skill's log.md honestly: one line per step, the move you chose and why.

When finished, save:
- {OUT}/final-report.md : the final report exactly as the user would receive it.
- {OUT}/handover.md : the chat handover exactly as the user would see it.
Then return to me ONLY (under 120 words): the sequence of moves you chose (one line),
how many review rounds ran and the setting used, total searches used, and whether you
used separate agents or played the roles yourself.
