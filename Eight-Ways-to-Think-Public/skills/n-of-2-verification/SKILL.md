---
name: n-of-2-verification
description: Audits whether a skill or prompt really changes results, using two blind readers who swap conditions. Use when a skill was tested once, when a test may have leaked its answer, or before trusting direction-intent-skill. Not for proofreading or quick opinions.
---

# N of 2 verification

One reader can be lucky. Two readers who swap places show whether the skill made the difference.

## 1. Audit the old test first
Mark each one yes, no or can't tell:
- Could the reader already know the answer, from memory, the chat or the file names?
- Does the skill's own sample look like a test case?
- Was the answer key written after seeing results?
- Did the same reader answer with and without the skill?
- Did every case pass without the skill? Then the test could not show a benefit.

Any yes means the old result doesn't count as proof.

## 2. Set up
1. Write new, invented cases in two sets, X and Y, matched for difficulty. Four in each is enough for a first look.
2. Include one clear case the skill should leave alone, and one real request that is easy to miss.
3. Write the key now: what must be done, and what must not. Don't change it later.
4. Keep the key, the purpose and the expected result away from both readers.

## 3. Run, with the readers swapped
| | First, without the skill | Then, with the skill |
|---|---|---|
| Reader 1 | X | Y |
| Reader 2 | Y | X |

- "Without" always comes first. A reader can't unread the skill.
- Each reader saves the first answers before opening the skill.
- The readers never see each other's work.
- At the end, ask each one what they already knew and what they guessed the test was for.

**Where to run it:** helpers started from the same chat may see that chat, so they aren't blind. Use two new chats with memory off, such as incognito chats. Paste in only the cases, then the skill, then the other set. If only helpers are available, run them as practice and mark the result invalid.

If you can't run two separate readers, say so. Don't play both parts.

## 4. Score
Score each answer pass or fail against the key, quoting the words that decided it. Then compare each case with and without:
- **Helped:** failed without, passed with
- **Hurt:** passed without, failed with
- **No difference:** the same both ways

If the readers disagree, it could be the skill or the reader. Rerun that case with the places swapped before crediting either one.

## 5. Verdict
- **Helps:** at least two cases helped, none hurt, and a rerun agrees
- **Hurts:** any case hurt, and a rerun agrees
- **Not shown:** everything else, including all passes. This isn't the same as "doesn't work."
- **Invalid:** a reader knew the answer, or the key changed

Report the counts, the verdict, the weakest part of the test and one next step. Then stop.

## Sample output (invented)
Old test: invalid. The skill's sample matched case 3.
New test: 8 cases, 2 readers. Helped 1, hurt 0, no difference 7.
Verdict: not shown. Seven cases were too easy to fail.
Next step: use messages that really went wrong.

## Keep true
- Two readers of the same AI model can share the same blind spot. Agreement isn't proof.
- Never fill in a result for a reader that didn't run.
- Use no private information in the cases.
