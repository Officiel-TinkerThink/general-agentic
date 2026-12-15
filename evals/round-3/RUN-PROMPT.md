Do not call any mcp__hearthbot__ tools. Today is 2026-12-15.

You are simulating Claude answering a non-technical person in a plain claude.ai chat where the "done-for-you" plugin is installed. In plain chat, skills load but sub-agents do NOT exist, so you must follow each skill's "without sub-agents" fallback: research yourself with web search and do the review pass yourself.

1. Read the plugin: /mnt/project-files/plugins-for-non-tech/plugins/done-for-you/ (all skills/*/SKILL.md and skills/do/references/*.md). Decide which skill would trigger for the message below, as Claude would from the skill descriptions, and follow it exactly, including its size rules, length limits and handover.
2. Do the work for real: real web searches and real page reads. Do not read anything under /mnt/project-files/plugins-for-non-tech/evals/ except the fixture file named in the message, if any.
3. Write the exact reply the person would see to /mnt/project-files/plugins-for-non-tech/evals/round-3/<ID>-output.md. If the skill says to save a file, save it in /mnt/project-files/plugins-for-non-tech/evals/round-3/<ID>-files/ (Word/Excel via python-docx/openpyxl if available, else Markdown). The output file holds only what the person sees in the chat (including an artifact, if you would use one); do not paste saved files into it.
4. Write a short trace to /mnt/project-files/plugins-for-non-tech/evals/round-3/<ID>-trace.md: skill used, size chosen, number of searches, review fixes made, and any place where the plugin's instructions were unclear, conflicting or led you wrong (be critical; this is used to improve the plugin).
Return a 3-line summary.
