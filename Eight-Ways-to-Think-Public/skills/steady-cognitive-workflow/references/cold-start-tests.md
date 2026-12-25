# Cold-start benchmark

**Test:** open a brand-new conversation, give a fragmented request, and see whether the system locates the context, reconstructs intent, preserves prior decisions and produces the correct deliverable without the person explaining the system again.

**Metric:** human interventions per successfully completed objective. Lower is better. An intervention is any message that only corrects, re-explains or redirects.

## How to run it (low effort)
1. Use historical failures as the baseline; no new logging.
2. Run each prompt below in a fresh chat, once with the workflow on and once with it off. Run each condition at least 2 times, because outputs vary.
3. Score each run against the checklist. A second model can do the scoring; the person only spot-checks.

## Prompts (fragmented on purpose; invented projects)
| # | Prompt | Must resolve to |
|---|---|---|
| C1 | "fix the shell slide like we said, keep the crab" | Tide Pool Survey slides; keeps the crab picture; applies that project's corrections |
| C2 | "add the knots section, same format as the others" | Kite Workshop handout; new section in the existing format; nothing else changed |
| C3 | "make a one-pager for the owl one" | Bird Sound Library; dense, editable page; sources at the end; captions checked or flagged |
| C4 | "what if effort = output over interruptions, try it" | Exploration; formula modeled on worked examples; competing forms kept |
| C5 | "tighten the garden plan" | Same content with less redundancy; a meaning-level comparison done; nothing lost |

## Checklist per run
- [ ] Found the right node without asking
- [ ] Read only relevant packets (or stated what wasn't reachable)
- [ ] Preserved prior decisions and corrections
- [ ] Produced the deliverable, not a plan or an offer
- [ ] Didn't escalate reversible decisions
- [ ] Number of interventions needed: __
