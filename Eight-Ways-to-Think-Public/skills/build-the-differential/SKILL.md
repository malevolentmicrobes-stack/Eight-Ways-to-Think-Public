---
name: build-the-differential
description: Keeps rival explanations open and finds the check that best separates them. Use when something has more than one plausible cause or reading, or when an explanation was accepted quickly. For reasoning, projects and AI behavior, not medical decisions.
---

# Build the differential

## Do it
1. State what needs explaining, separate from any explanation of it.
2. List explanations that work differently. Include:
   - the obvious one
   - one that would be costly to miss
   - one where the observation itself is wrong
   - "something not on this list"
3. For each, write what you would expect to see if it were true, and what would count against it.
4. Mark evidence that fits every explanation. It can't help you choose.
5. Find the cheapest check whose result would differ between the leading explanations.
6. Run it if you can. Then update the list, and say what moved and why.

More than one explanation can be true. Say so when they could be working together.

## Sample output (invented)
To explain: the AI keeps marking unfinished chores done.
- A. "Done" was never defined. Expect: adding a definition fixes it.
- B. It can't see the evidence. Expect: adding the evidence fixes it.
- C. It trusts the app's checkmark over everything else. Expect: neither fixes it while the checkmark is visible.
Doesn't help: "it's wrong often." All three predict that.
Best first check: the same case with a definition added and nothing else changed.
Status: open. The check has not been run.

## Keep true
- Don't rank by which explanation came first or sounds best.
- Don't give percentages without data behind them.
- Leave it open if the evidence doesn't decide.
