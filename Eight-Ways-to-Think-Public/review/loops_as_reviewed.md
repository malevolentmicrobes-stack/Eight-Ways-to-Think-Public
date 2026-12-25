# The loops of The Rise

*24 December 2026. Work of @DrMidazolam, Malevolent Microbes. Written with Claude. For anyone who later asks why the game works the way it does.*

> **What the player wants: next gate, next fight.**

Every loop below has one job: get the player to the next gate, wanting it.

## 1. The rule for a loop

This comes from the JARVIS and Octave work, turned into game rules.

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
| 1 | **Gate** | See a gate, prepare, fight, it opens, see the next | Both | **Broken.** One ring, at level 4 |
| 2 | **Fight** | Strike, win, choose: befriend, devour or free, get stronger, fight harder | Snowball | Works |
| 3 | **They learn you** | Repeat a power, creatures resist it, switch powers, they slowly forget | Level | Works |
| 4 | **Chemistry** | Gather, break down, make, use it, reach new matter | Snowball | Works. Few fights need it |
| 5 | **Home** | Build, friends work, carbon comes in, home grows, new buildings open | Snowball | Works |
| 6 | **Land** | Take quartz, wood or spores, it shrinks, it grows back | Level | Works |
| 7 | **Fall** | Fall apart, return as strand, cell, plant, reach home, come back with a stronger power | Both | Works. A boss heals 30% when you fall |
| 8 | **Away** | Leave, friends and yeast keep working up to 8 hours, collect | Snowball | Works. Nothing new waits for you |
| 9 | **Story** | Change one thing, it spreads, meet it later, learn it was yours | Both | Works once, at the end |

## 4. Where it breaks: the gate loop

*Read in the game code.*

| Level | The big fight today | What pulls you on after it |
|---|---|---|
| 1 | None you must win to grow | "Grow your home" |
| 2 | An elder, for a heart crystal | "Grow your home" |
| 3 | A raid, then another elder | "Grow your home" |
| 4 | **The Gatekeeper, at the ring** | "Grow your home" |
| 5 | One raid | The last question, then nothing |

**So the player fights, then reads a chore.** The next fight stays hidden. That is the likely boredom.

## 5. The fix: a gate on every level

*Proposed. Not built.*

1. **You can always see the next gate.** The ring stands at level 1, closed.
2. **Winning shows the next one.** Within seconds, the camera turns to it.
3. **Each gate needs what you just made.** That ties chemistry to the fight.
4. **You can knock early.** Go in weak, lose, and know what you need.
5. **After the last gate, a new one opens** with a fight that learned from you.

| Gate | Guard | What you made helps like this |
|---|---|---|
| 1 | One strong creature | Aether fog puts its helpers to sleep |
| 2 | Elder | Ethanol, for a second fog or falling fruit |
| 3 | Elder and a small raid | Silicon-hardened weapon or tower |
| 4 | The Gatekeeper | A vanillin giant at your side |
| 5 | The Gatekeeper returns | It resists the power you used most |

**Knockout test for each gate:** a script plays it with the made thing and without it. If both feel the same length, the chemistry is decoration.

## 6. Threads and rooms, reduced

From the first plan. **Rooms** are places you walk. **Threads** are ideas that cross them.

| Room | Its gate teaches | Threads that cross it | State |
|---|---|---|---|
| **Chemistry** | Matter changes, and nothing is lost | Carbon, silicon, heat, yeast | Built |
| **Molecular** | One small letter can change a body | DNA, RNA, plasmids | Later |
| **Cellular** | A cell can remember | Microbes, immune memory, viruses | Started, parked |
| **Home** | What you keep, and who stays | Friends, light and dark | Built |

**The thread under all of them:** one small change gets copied, and the copies change everything. You answer for what you set loose.

**What did not change since the first plan:** test it before you trust it. Say how sure you are. Finish one room before the next.

## 7. What this file does not know

- No outside player has tried the game.
- "Likely boredom" is a reading of the code and of one player's words.
- Fight lengths and gate order are first guesses.
