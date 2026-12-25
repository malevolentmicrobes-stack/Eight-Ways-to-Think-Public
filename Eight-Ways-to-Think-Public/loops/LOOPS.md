# The loops of The Rise

*24 December 2026. Work of @DrMidazolam, Malevolent Microbes. Written with Claude. For anyone who later asks why the game works the way it does.*

> **What the player wants: next gate, next fight.**

Every loop below has one job: get the player to the next gate, wanting it.

## 1. The rule for a loop

This comes from our earlier design work on thinking tools, turned into game rules.

| Idea | In plain words | In the game |
|---|---|---|
| **Do, store, return. Then draw it.** | Act first. Keep what you got. Come back and use it. Explain last. | Fight, keep the prize, use it at the next gate. Text comes after. |
| **Belongs, feeds, resembles** | Three different links. Only "feeds" moves anything. | A step counts only if it gives the next step something it needs. |
| **Knock one out** | Remove a step and see what stops. | Nothing stops? That step is decoration. Cut it or connect it. |
| **Put away, come back** | Resting work needs a time to return. | What you leave behind should be different when you return. |

**Theory Weaver's part:** build a rough model, tip it, see what moves. A wrong first guess costs nothing. In the game: guess what the heat will do, then heat it.

## 2. Two kinds of feedback

- **Snowball:** more makes more. It feels strong, then gets boring without a limit.
- **Level:** something pushes back. It keeps the game a game.

**A good loop has both.** The snowball brings you to the gate. The gate pushes back.

## 3. The loops, as built

| # | Loop | Goes round like this | Feedback | State |
|---|---|---|---|---|
| 1 | **Gate** | See a gate, prepare, fight, it opens, see the next | Both | **Hidden.** The fights exist. Only one looks like a gate |
| 2 | **Fight** | Strike, win, choose: befriend, devour or free, get stronger, fight harder | Snowball | Works. Freeing gives goal credit, little strength |
| 3 | **They learn you** | Repeat a power, creatures resist it, switch powers, they slowly forget | Level | Works |
| 4 | **Chemistry** | Gather, break down, make, use it, reach new matter | Snowball | Works. Few fights need it |
| 5 | **Home** | Build, friends work, carbon comes in, home grows, new buildings open | Snowball | Works |
| 6 | **Land** | Take quartz, wood or spores, it shrinks, it grows back | Level | Works |
| 7 | **Fall** | Fall apart, return as strand, cell, plant, reach home, come back with a stronger power | Both | Works. Bosses and elders heal 30% when you fall |
| 8 | **Away** | Leave, friends keep working up to 8 hours, collect | Snowball | Works. Yeast finishes one batch, then waits |
| 9 | **Story** | Change one thing, it spreads, meet it later, learn it was yours | Both | **Loose.** You can skip the gray places and lose nothing until the ending |

## 4. Where it breaks: the gate loop

*Read in the game code, then checked by a second reader.*

| Level | The fights you need | What the screen says after a win |
|---|---|---|
| 1 | One creature | "Grow your home" |
| 2 | An elder | "Grow your home" |
| 3 | A raid, then another elder | "Grow your home" |
| 4 | **The Gatekeeper and the last two elders** | An elder's place, or "Grow your home" |
| 5 | One raid, after the last question | Treasure, quartz, small fights |

**The fights are there. The pull is missing.** You win, then read a chore. Only the Gatekeeper stands at something that looks like a gate.

## 5. The fix, smallest first

*Proposed. Not built.*

1. **After every big win, the camera turns to the next guard.** The goal line shows its name, distance and reward. **Build this alone, then test it.**
2. **Each elder stands at a ring,** like the Gatekeeper does. Same ring, already made.
3. **Losing costs seconds.** At a gate you restart beside it, with one line: bring this. The long fall stays for the open world.
4. **Each gate rewards what you just made.** Ingredients sit on small guarded spots on the way.
5. **After the last gate, a new one opens** with a guard that learned from you.

| Gate | Guard | What you made helps like this |
|---|---|---|
| 1 | One strong creature | Aether fog puts its helpers to sleep. The arena holds a spare flask |
| 2 | Elder | Ethanol: gentle heat for more fog, or stronger heat for ethylene, which ripens fruit |
| 3 | Raid, then elder | Silicon hardens your weapon or tower |
| 4 | Two elders, then the Gatekeeper | Vanillin lets you win over a giant for free |
| 5 | The Gatekeeper returns | It resists the power you used most |

**These effects are game rules.** The true parts: ether vapor can put people to sleep and burns easily. Ethylene ripens many fruits. Silicon is hard but brittle. Vanillin is the vanilla flavor.

**Knockout test for each gate:** a script plays it with the made thing and without it. If both take the same time, the chemistry is decoration.

## 6. Threads and rooms, reduced

From the first plan. **Rooms** are places you walk. **Threads** are ideas that cross them.

| Room | Its gate teaches | Threads that cross it | State |
|---|---|---|---|
| **Chemistry** | Matter changes, and every atom is kept | Carbon, silicon, heat, yeast | Built |
| **Molecular** | One small letter can change a body | DNA, RNA, plasmids | Later |
| **Cellular** | Some immune cells remember past germs | Microbes, immune memory, viruses | Started, resting |
| **Home** | What you keep, and who stays | Friends, light and dark | Built |

**The thread under all of them:** one small change gets copied, and the copies change everything. You answer for what you set loose.

**What did not change since the first plan:** test it before you trust it. Say how sure you are. Finish one room before the next.

## 7. What this file does not know

- No outside player has tried the game.
- "Likely boredom" is a reading of the code and of one player's words.
- Fight lengths and gate order are first guesses.

## 8. What the readers said

*Comments on the first version, kept so later people can see what changed. All readers are Claude agents.*

**Impatient player**

- On "So the player fights, then reads a chore.": This is where I quit. Replace the chore line with the next guard: name, distance, one reward. Point the camera at it, with a Go button.
- On "Go in weak, lose, and know what you need.": Losing must cost seconds. Restart me at the ring, skip strand, cell, plant, and show one line: bring this. The long fall here would make me close the tab.
- On "Aether fog puts its helpers to sleep": Guarantee gate 1 a refill. Ethanol brewing opens at level 2, so level 1 has one found flask. Let the guard's arena drop another, so losing or choosing ethylene still allows aether.
- On "Each gate needs what you just made.": Make gathering a fight. Put each ingredient on a small guarded spot along the road to the gate, one minute away at most. Yeast works while I brawl.
- On "You can always see the next gate.": Build this first, alone: after any big win, turn the camera to the next elder or ring and put its name in the goal line. Test it before adding new gates.

**Theory Weaver**

- On "The Gatekeeper, at the ring": Add two more elders here. Level 5 costs three heart crystals: four elders in all, plus the Gatekeeper. The goal arrow already sends you to them. Show that as the pull.
- On "Leave, friends and yeast keep working up to 8 hours, collect": Say friends keep working up to 8 hours. A yeast batch takes 15 seconds, so give yeast a long job that finishes while you are away.
- On "Works once, at the end": Knockout test: skip changing the Drift and you still grow every level; you lose six carbon. Make the colored crowd give the next gate something it needs.
- On "Aether fog puts its helpers to sleep": Aether is a level 2 recipe, though level 1's found flask can give one fog. Keep that flask for Gate 1, or open Aether at level 1.
- On "None you must win to grow": Level 1 asks you to befriend, devour or free a creature, usually after beating it. Write: one small fight. Then make that creature point at the first gate.

**Science and rights**

- On "Ethanol, for a second fog or falling fruit": Show the middle step for fruit: ethanol makes ethylene, and ethylene ripens and loosens fruit. Ethylene needs acid and strong heat.
- On "What you made helps like this": Add one line: "These effects are game rules." Real facts: ether vapor causes sleep and burns easily; vanillin is a vanilla flavor molecule; silicon is hard but brittle.
- On "A cell can remember": Name which cells: some immune cells remember past germs, and some bacteria keep pieces of virus DNA. Viruses themselves are not cells.
- On "Matter changes, and nothing is lost": Say "every atom is kept". Atoms are conserved in chemical reactions, while useful material and energy can still slip away.
