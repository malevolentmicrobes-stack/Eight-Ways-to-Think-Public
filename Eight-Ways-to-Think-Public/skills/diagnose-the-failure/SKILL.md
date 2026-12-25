---
name: diagnose-the-failure
description: Finds the level where a line of reasoning, a prompt or a skill went wrong, so the cause gets fixed and not the symptom. Use when a result is wrong, a fix didn't hold, or the same error returns. Not for medical decisions.
---

# Diagnose the failure

## Start with the evidence
Quote the exact output that failed and what was expected. If the expectation was never stated, that may be the diagnosis.

## Check the levels in order
1. **Question:** was this the right question?
2. **Details:** did the cases vary what matters, one thing at a time?
3. **Rule:** does the rule fit every case, or could another rule fit equally well?
4. **Match:** was this the right reasoning to borrow?
5. **Transfer:** what assumption came along that isn't true here?
6. **Standard:** has the person's view changed since the rule was written?
7. **Execution:** was the reasoning sound but the instruction unclear or ignored?

An early error can cause everything below it, so look for the earliest level that broke. If two levels could explain it, use build-the-differential.

## Confirm before fixing
1. Change only the suspected level.
2. Rerun the case that failed, plus one that worked.
3. If the failure stays, undo the change and try the next level.

## Sample output (invented)
Failed: the borrowed "Saved" rule marked swimming practice complete.
Looks like: Execution. The rule was followed exactly.
Earliest break: Question. "Complete" meant a record to one person and learning to another.
Fix: split it into two questions. Don't touch the rule.
Confirmed: not yet. Both cases need a rerun.

## Keep true
- Don't add an instruction until you know which level failed.
- "Likely cause" and "confirmed cause" are different. Say which one it is.
- Keep the failed case as a test.
