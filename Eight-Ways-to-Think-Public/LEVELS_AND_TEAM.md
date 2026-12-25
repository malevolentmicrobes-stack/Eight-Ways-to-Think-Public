# Levels, story in the game, and who did what

*24 December 2026. The one page every Claude works from. Builds on [KEY_MOMENTS.md](KEY_MOMENTS.md) and [STORY_AND_CHANGES.md](STORY_AND_CHANGES.md).*

## Main goal

Accurate science you explore by doing, in a game you want to come back to: **explore, build, come back**.

## What your notes ask for

**In one line:** the parts work, but nothing pulls you forward. The story stayed in the documents, goals jump around, and glitches break the home you are proud of.

| # | You said | What it means | How it serves the goal | Owner | State |
|---|---|---|---|---|---|
| 1 | "Where is the big cool story" | The story was never put in the game | Come back | Levels | Live, script-tested |
| 2 | "Goals are sometimes yeast or whatnot" | Each level needs a clear shape: path, home, bond | Explore | Levels | Live, script-tested |
| 3 | "Yeast ferment ethanol, Erlenmeyer" | Use the real words | Accurate science | Levels | Live, script-tested |
| 4 | "Show the reaction of boiling ethanol" | See chemistry happen on a bench | Accurate science | Levels | Live, script-tested |
| 5 | "My home is glitching as it got bigger" | The home grows over its own buildings | Build | Home | Live, script-tested |
| 6 | "Remove, replace, destroy" | You own your layout | Build | Home | Live, script-tested |
| 7 | "Glitchy when friends are with you" | Friends swing around you and block the view | Come back | Friends | Live, script-tested |
| 8 | "Order favorites, more each level" | Pick who walks with you; the party grows | Come back | Friends | Live, script-tested |
| 9 | "Sprint always showing" | A hint shows briefly, then stays away | Explore | Controls | Live, script-tested |
| 10 | "M for main map" | A full map you can read | Explore | Controls | Live, script-tested |
| 11 | "I keep hitting V" | Look changes move into the map | Explore | Controls | Live, script-tested |
| 12 | "Fields like The Ribs" | Place names and places need a reason to exist | Explore | Other Claudes review, then Levels | Live, script-tested |
| 13 | "Zip for git" | Safe to share, right credit, AI stated | Share it | Lead | Made |

## Story in the game, level by level

One short beat per level. Everything the player reads is plain and short.

| Level | Beat | Path goal | Home goal | Bond goal |
|---|---|---|---|---|
| **1 Matter** | A gray place where everything is identical. The Drift was here. | Heat the Erlenmeyer flask | First building | First creature: befriend, devour or free |
| **2 Ferment** | How does yeast know how to do this? | Sugar, yeast, ethanol | A working crew job | Two friends or two powers |
| **3 Edge** | The gray has spread. It copies whatever is loudest. | Quartz to silicon | Three buildings | Win or free an elder |
| **4 Giant** | The Gatekeeper guards the first change | Lignin to vanillin | Defended home | Face the Gatekeeper |
| **5 Epicenter** | **The first change was yours.** You can't undo it. You decide what it becomes. | Answer "What was I looking for?" again | The home stays | Everyone you met is still there |

## Rules for every builder

1. Three steps, then check: does this make it more fun to **explore**, **build** or **come back to**?
2. Find the cause. Fix that.
3. Science is true or labeled a game rule. No temperatures, amounts or treatment advice.
4. Old saves load. Works in 3D, anime and sketch. No flashing.
5. **From now on (your rule): one builder edits `game.js`.** Subagents plan and test.

**Your order:** quartz, mushrooms, Home, Levels, Friends, Gatekeeper.

## Contributions

*All live, 24 December 2026, tested by script. A person has yet to play it.*

| Who | What they added | How it fits the big picture | Checked |
|---|---|---|---|
| **Home builder** | Move or take down buildings. A growing home pushes buildings clear. | Build | Level 5: 0 of 14 buildings swallowed, was 5 to 11 |
| **Friends builder** | Steady places behind you, favorites, party of 2 up to 6 | Come back | Walking with 8 friends: view blocked 0% of the time, was 100% |
| **Levels builder** | Three goals per level, story beats, Gatekeeper entrance, ending, Erlenmeyer bench | Explore, come back, accurate science | Reached the ending: bright, dark and freeing, four lands |
| **Character inspector** | Friends stay above ground, keep apart, fade near the camera | Come back | Film strips, before and after |
| **Ethylene Veil Claude** | The Rot Line and Root Hollow, science review | Explore, accurate science | Lead kept the vanillin equation: C10H12O3 is coniferyl alcohol, a real lignin unit |
| **Terminal Claude** | Boredom review: level 3 needs a new action | Come back | Silicon now hardens your weapon or a tower you pick |
| **Lead** | Map on M, V key removed, hints show 7 seconds, clothes show your path, yeast works while you are away, quartz, mushrooms, git zip, joining and testing | All three | One script test per fix |

## Next

1. You play it. Levels 1 to 3 first.
2. Fix the worst thing you hit.
3. Open: friends still overlap in big fights. Fight length and level length are first guesses.
