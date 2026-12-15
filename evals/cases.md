# Test requests

Realistic requests from non-technical people: a boss at a drug distribution company and family members. Mixed sizes.

| ID | Size expected | Who | Request (typed as the person would) |
|---|---|---|---|
| Q1 | Quick | Boss | "quick: what's the difference between a PBF and an apotek? one of our new sales guys keeps mixing them up" |
| Q2 | Quick | Relative | "write a whatsapp message to my landlord pak Hendra that rent will be 3 days late this month because my salary is delayed. polite, in Indonesian" |
| S1 | Standard | Relative | "My parents are 65 and 68 and live in Jakarta. They only have BPJS. Should we add private health insurance for them? Which one?" |
| S2 | Standard | Boss | "Write a memo to all branch heads: starting January, cold-chain products must have their temperature logged twice a day, morning and afternoon, and any reading outside 2-8 C reported to QA the same day." |
| S3 | Standard | Boss | "Here's our sales by product for the last 6 months (sales.csv). Which products are slipping and what should we do?" |
| D1 | Deep | Boss | "Research the rules for selling and distributing medicines through online channels / e-commerce in Indonesia, and tell me what our distribution company needs to do to stay compliant. Take your time." |
| D2 | Deep | Relative | "Plan a 4-day family trip to Yogyakarta in late June: 2 adults, kids aged 6 and 10, from Jakarta, total budget 8 million rupiah including transport." |

How each was run:
- Cases run in **plain-chat mode** (no sub-agents): one session follows the plugin's skill and does research and review itself. This is what people on claude.ai chat get.
- Cases run in **full mode** (Cowork / Claude Code): the lead follows the `do` skill and sends real `researcher`, `critic` and `fact-checker` agents.
