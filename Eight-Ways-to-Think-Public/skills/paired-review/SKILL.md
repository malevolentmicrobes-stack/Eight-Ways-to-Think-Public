---
name: paired-review
description: Use when the person asks for independent reviewers, critics or subagents to review a page, code, prompt, talk or paper before they rely on it. Not for a quick opinion or proofreading.
---

# Paired review

The goal is a better piece of work that costs the person less time. A pile of reports isn't the goal.

## Set up
1. Use the roles the person named. If they named none, pick the two most likely to find something that matters.
2. Give each role two reviewers with different jobs:
   - **Simple errors:** what would waste the person's time or lose their work?
   - **Another direction:** what would work differently, and what would be given up?
3. Write one short brief for all of them: what the work is for, who uses it, the rules it must follow, and the claims made about it. Ask them to try to disprove those claims.
4. Keep the brief neutral. Don't name the author, defend the work or say what you expect them to find.
5. Tell them the work is partial. They must say what to keep, not only what is wrong.
6. Give each one a copy to work on. They don't change the original.
7. If the reviews run heavy tests, start three or four at a time. An overloaded computer makes good work look broken.

## What each report contains
Under 450 words:
- **Keep:** up to three things.
- **Findings or directions**, worst first. Mark each one TESTED, READ or OPINION. Give the steps to repeat it and the smallest fix.
- **Skip:** what isn't worth doing.
- **If only one thing.**
- What wasn't checked.

## Judge the reports
A report is a claim, not an instruction.
1. Repeat a finding yourself before accepting it. For code, write a test that fails first. For a factual claim, open the source.
2. Accept, adapt or decline each finding. Give the reason when you decline.
3. Where reviewers disagree, choose the option with the best evidence. Mention the disagreement only if it changes what the person should do.
4. Don't add every suggestion. One reviewer's preference isn't a defect.

## Fix and check
- If the person asked for a review only, stop at the findings. If they asked for fixes, make them now.
- Keep everything outside the accepted findings as it was.
- Undo each important fix once and confirm that the test fails. A test that can't fail proves nothing.
- After the fixes, run the full check again, not only the new tests.

## Tell the person
Lead with whether they can use it now and what they need to do. Then:
- the errors that mattered, in plain words, including any earlier claim of yours that was wrong
- for each role, the simple errors and the other direction, in one line each
- what you declined and why
- what wasn't tested

Then stop. Don't start another round unless real use turns up a problem.
