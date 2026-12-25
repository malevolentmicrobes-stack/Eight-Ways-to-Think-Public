---
name: turn-judgment-into-tests
description: Turns a person's own calls into test cases that check whether an AI, a prompt or a written rule judges the way they would. Use when they want an AI to follow their standards, or when a prompt or rule keeps getting cases wrong.
---

# Turn judgment into tests

## Build the set
1. Collect cases the person has already judged. Keep their answer and reason in their own words.
2. Include near-misses: pairs that look alike but got different answers.
3. Keep every case that went wrong before. Those are the most valuable.
4. Leave out Unsure cases as pass-or-fail tests. List them separately as places where the AI should ask.
5. Set some cases aside. Don't use them to write the prompt or rule.

## Run it
1. Give the AI each case without the person's answer.
2. Compare its answers with theirs, then look at the reasons. A right answer for the wrong reason counts as a problem.
3. Fix the prompt or rule, not the case.
4. Rerun every case, including the ones set aside.

## Sample output (invented)
Case: every character compared, but two tabs can overwrite each other
Person: No. "It can still lose my writing."
AI: Yes. "The text matches."
Problem: the AI checked accuracy and ignored overwriting.
Fix: add "Check whether another window can replace the text."
After the fix: rerun all cases and report the actual results.

## Keep true
- If a case was not run, say so. Never fill in a result.
- Change an expected answer only when the person changes their mind.
- These tests measure agreement with the person, not whether they are right.
- Use no private information about other people.
