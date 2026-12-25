# GOAL

> **A game you can't put down, built on true science you explore and test.**

Read this file first. Every session, every AI. **In a hurry? Read section 1, then section 8.**

## 1. Now

**Perfect the chemistry level of The Rise.** The work is six steps, in [SIX_STEPS.md](SIX_STEPS.md). Then stop and play it.

**Drift check, before any new idea:** does the player make something here that the next stop needs?
**Yes:** build it. **Later:** put it in Loom and keep going.

## 2. The string

```
MATTER ===== BIOCHEMISTRY ===== DNA ===== CELL ===== YOU
  now          the bridge       later     later     home, crew
```

<!-- DOTS START: built by review/build_rise_loom.py -->
## Dot plan: every idea, its rooms and its next step

**● in the game code. ○ open idea.** Always open: add ideas any time. Rows crossing the most rooms come first. **Change** is the number in [STORY_AND_CHANGES.md](STORY_AND_CHANGES.md).

| Thread | Chemistry | Molecular | Cellular | Medicine | Philosophy | Physics | Music | Home | What we know | Next step | Change |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Ethylene** | ● |  | ○ |  |  |  |  | ○ | Ethanol loses water. Gives carbon in the game today. Ripens fruit in real plants. | Make one plant at home ripen. | 1, 5 |
| **Explore vs exploit** | ○ |  |  |  | ○ |  |  | ○ | Tension and axis. Look for something new, or use what already works. | Notice when a player leaves a safe recipe to try a new one. |  |
| **Test it first** | ○ |  |  |  | ○ |  |  | ○ | Bridge, both ways. Exploration brings a question to test. The result becomes knowledge you can trust, with a limit. | Step 6: change the heat, see which product you get. | 15 |
| **Virus [RNA]** |  | ● | ● | ○ |  |  |  |  | An RNA strand in a shell. Needs a cell to copy itself. | Rename from the current virus. Fix where the copy happens. |  |
| **Alchemy** | ● |  |  |  |  |  |  | ● | Seven recipes run in the game code. | Play all seven. Note where it drags. | 1 |
| **Biochemistry** | ● | ○ |  |  |  |  |  |  | Bridge, both ways. Cells build DNA letters from small molecules. Genes make enzymes, and enzymes run the reactions. | Step 6: yeast brews the ethanol flask. | 7 |
| **Breath** | ○ |  | ○ |  |  |  |  |  | Oxygen in, carbon dioxide out. Flow between lung, blood and cells. | Decide what the player moves. |  |
| **Calm after a win** |  |  |  |  | ○ |  |  | ○ | Idea from the friends-and-choice change: after a win the creature stays down and calm while the player chooses. Walking off uses the existing X ending. | Check the X ending exists in game code, and that the choice is not a menu. |  |
| **Chaos vs order** |  | ○ |  |  |  | ○ |  |  | Tension, axis and element. An element is a smallest piece that can branch without end. Axis: how much a tiny change grows. | Let one small change cross a world. |  |
| **Devour path to the end** |  |  |  |  | ○ |  |  | ○ | Script-tested: a player who only devours is never given the first building goal. A player who spares one is. | Let devouring count for that goal, and give every level a bond goal devourers can finish. | 12 |
| **Epigenetics** |  | ○ | ○ |  |  |  |  |  | Same DNA letters. Switches turn a gene up or down. | Find one switch the player can feel. |  |
| **Euclid vs abstract** |  |  |  |  |  | ○ | ○ |  | Tension. Axis: drawn, or only thought. | Try a room where parallel lines meet. |  |
| **Evolution vs design** |  | ○ | ○ |  |  |  |  |  | Tension. Axis: who chooses the trait. | Let the player do both and compare. |  |
| **Exploration** |  |  |  |  | ○ |  |  | ● | You go somewhere and notice something odd. | Let one odd thing in the chemistry level raise a question. | 15 |
| **Fast level checks** | ○ |  |  |  |  |  |  | ○ | With drawing off, one empty minute of play ran in under a second by script. Starting the game took about 16 seconds. | Write one short script per level: path, home, bond, then save and reload. A person still judges fun. |  |
| **Fermentation** | ● |  | ○ |  |  |  |  |  | Glucose to acetaldehyde to ethanol. Yeast cells do this. | Check the combined equation. | 1, 7 |
| **Field notes** |  |  | ● |  |  |  |  | ○ | Cards you unlock. They work only in the lymph node today. | Later: a page for each test you run. |  |
| **Hall of Wrong Ideas** | ○ |  |  |  | ○ |  |  |  | Old theories work here, and only here. | Choose one old idea to break by a test. |  |
| **Immune memory** |  |  | ● | ○ |  |  |  |  | Cells remember a virus they met. | Show long-lived cells moving to bone marrow. |  |
| **Intro screen** |  |  |  |  | ○ |  |  | ● | Three questions, then a character and rules. | Make light, dark and path clear at the start. | 3 |
| **Knowledge** |  |  |  |  | ○ |  |  | ○ | What you can trust so far, how you know, and where it stops. | Write one result with its limit. | 15 |
| **Lactate** | ○ |  | ○ |  |  |  |  |  | Reduction of pyruvate in cells. | Recipe waits for your yes. |  |
| **Light vs dark** |  |  |  |  | ○ |  |  | ● | Tension. Befriend or devour works in the game code. | Make dark a full path with its own power. | 12 |
| **Live vaccine** |  |  | ● | ○ |  |  |  |  | A weakened virus. It must copy itself to teach the body. | Show it copy gently. |  |
| **Memory vs forgetting** |  |  | ○ |  |  |  |  | ○ | Tension. Axis: how often you return. | Let one unvisited place change. |  |
| **Microbes that evolve** |  |  | ○ | ○ |  |  |  |  | Random change, then survival. This is selection. | Show survivors, not a lesson learned. |  |
| **Music building** |  |  |  |  |  |  | ○ | ○ | Build in patterns and the land plays them back. | Try four notes at home. |  |
| **Natural vs artificial** | ○ |  |  | ○ |  |  |  |  | Tension. Axis: where it was made. Safety is a separate axis. | Make vanillin both ways. |  |
| **Oppenheimer** |  |  |  |  | ○ | ○ |  |  | True knowledge, heavy use. You answer for what you release. | Give one power a lasting cost. |  |
| **Photosynthesis** | ○ |  | ○ |  |  |  |  |  | Reduction of carbon dioxide, driven by light. | Recipe waits for your yes. |  |
| **Placebo** |  |  |  | ○ | ○ |  |  |  | Belief can change how sick feels. | Belief never clears a virus. |  |
| **Plasmid** |  | ○ | ○ |  |  |  |  |  | A small DNA circle. Can copy and spread a trait between cells. | Paper test: does a friend ask what if? | 10 |
| **Rebirth climb** |  | ● | ● |  |  |  |  |  | Strand, cell, plant, then yourself. | Animal and human split off after level one of The Rise. |  |
| **Romanticism, empiricism, industry** |  |  |  |  | ○ |  |  | ○ | Element with three axes: wonder, testing, output. A place can be high in all three. | Let machines scare one wild visitor. |  |
| **String theory** |  |  |  |  |  | ○ | ○ |  | Unproven. Beautiful math. | Keep the unproven label. |  |
| **Word swap** |  | ○ |  |  | ● |  |  |  | Change one word on the Long Road and the rules change. Cousin of a letter change. | Link one word to one gene. |  |
| **A reason to return** |  |  |  |  |  |  |  | ○ | Read in the code: once the Gatekeeper is beaten, loading a level 5 home starts no new raid. | At level 5, start one existing raid some time after you return. |  |
| **Aether** | ● |  |  |  |  |  |  |  | Two ethanol join and lose one water. | Try the heat choice: ether or ethylene. | 1, 2, 5 |
| **Characters** |  |  |  |  |  |  |  | ● | Five of ten can walk in The Rise. | Perfect these five first. | 11 |
| **Combine powers** |  |  |  |  |  |  |  | ● | Pair two of eight powers. | Find the pair people love first. |  |
| **Computer viruses** |  | ○ |  |  |  |  |  |  | Code that can copy and spread. | Keep it clear that this is a rhyme with biology. |  |
| **Coniferyl alcohol** | ○ |  |  |  |  |  |  |  | Reduction step on the way to lignin in wood. | Recipe waits for your yes. |  |
| **Crew** |  |  |  |  |  |  |  | ● | Friends work while you explore. | Let the crew run one chemistry step. | 11 |
| **DNA helix** |  | ● |  |  |  |  |  |  | You can become a strand. It twists left. Common DNA twists right. | Flip the twist. | 1 |
| **Fungus vaccine** |  |  |  | ○ |  |  |  |  | An idea to explore. None licensed as of late 2025. | Label it future science. |  |
| **Helpers check, one builds** |  |  |  |  |  |  |  | ○ | Idea from the 24 December speed review. Helpers plan, test copies and review science at the same time. One builder edits game.js, because levels, home and friends share the same lines. | Each helper hands over one exact change and one script that fails today. The builder adds one, runs all scripts, then takes the next. |  |
| **Learned tricks** |  |  |  |  |  |  |  | ● | Enemies learn a trick you repeat. This is learning, separate from evolution. | Keep the word evolve out of it. |  |
| **Letter change** |  | ○ |  |  |  |  |  |  | One RNA letter: same protein, changed protein or cut short. | Offer it as a rare find on the strand. |  |
| **Microscope** |  |  | ● |  |  |  |  |  | Slide view of the lymph node. | You check the cell drawings. |  |
| **Mineral names** | ● |  |  |  |  |  |  |  | The game calls most rock silicate. | Step 3: rename stone to mineral and convert old saves. | 1, 13 |
| **Newton vs Einstein** |  |  |  |  |  | ○ |  |  | Tension. Axis: speed and gravity. Both agree when things are slow and gravity is weak. | Build one place where clocks differ. |  |
| **Plato's Cave** |  |  |  |  | ○ |  |  |  | You see shadows and build from guesses. | Let a test reveal the shape. |  |
| **Quantum** |  |  |  |  |  | ○ |  |  | Outcomes come as odds until measured. | Find one rule a player can feel. |  |
| **Silicon** | ● |  |  |  |  |  |  |  | Reduction. Carbon takes the oxygen from silicate rock. | Step 4: ask for quartz. Still Basin and The Long Road have it. | 1, 13 |
| **Stoics vs Epicureans** |  |  |  |  | ○ |  |  |  | Tension. Axis: give up, or enjoy. | Give each side a real strength. |  |
| **Vanillin** | ● |  |  |  |  |  |  |  | Oxidation of lignin from wood. | Check the full equation. |  |

Rules for changing dots: [DOT_MAP.md](DOT_MAP.md). The first dots, with side voices: [FIRST_PLAN.md](FIRST_PLAN.md).
<!-- DOTS END -->

## 3. The bridges

A bridge joins two places and carries something **both ways**.

### Bridge 1. Biochemistry: matter and DNA

| Way | What crosses |
|---|---|
| Chemistry → DNA | Cells build DNA letters from small molecules |
| DNA → chemistry | Genes make enzymes, and enzymes run the reactions |

### Bridge 2. The test: exploration and knowledge

This is the other bridge you were looking for.

| Way | What crosses |
|---|---|
| Exploration → knowledge | You notice something odd, ask a question, test it. The result earns trust. |
| Knowledge → exploration | Every result has a limit. The limit shows where to look next. |

| Your word | Its job |
|---|---|
| Exploration | Finds the question |
| Science, empiricism | Tests it |
| Knowledge, epistemology | Asks how sure we are, and why |

A test **supports** or **breaks** an idea. It leaves room to learn more.

### Both bridges meet in one flask

Step 6: yeast brews ethanol (bridge 1). You change the heat and see what forms (bridge 2). You can play both bridges with no new world.

### A possible third bridge: the code

Letters make words. DNA letters make genes. Change one, and the meaning can change. **This one is a likeness**, so it stays a dotted line in Loom.

## 4. Who does what

| Role | Who | Job |
|---|---|---|
| **Decides** | You | Goal, fun, final word on science |
| **Builds** | The other Claude, in Ethylene Veil | Changes the game code. The only one who does. |
| **Keeps the map** | This Claude, in Eight Ways | GOAL, SIX_STEPS, Loom, decisions |
| **Reads** | Loom reader, code reader, Gifted Millennial, Dr. Midazolam voice, game developer | Comment when you ask. Advice only. |

## 5. How the work stays safe

| What | Where it lives |
|---|---|
| Goal, roles, decisions | This file |
| What to build | [SIX_STEPS.md](SIX_STEPS.md) |
| Every idea, its rooms and links | [Rise Loom](pages/Rise%20Loom.html) |
| The list that Loom is made from | [review/build_rise_loom.py](review/build_rise_loom.py) |
| Dot map: ideas across rooms, always open | [DOT_MAP.md](DOT_MAP.md) |
| First plan, with side voices | [THREADS_AND_ROOMS.md](THREADS_AND_ROOMS.md) |
| First plan with all reader comments | [FIRST_PLAN.md](FIRST_PLAN.md) |
| Reader comments | [review/comments.jsonl](review/comments.jsonl), [review/round2.jsonl](review/round2.jsonl) |

**Three habits**

1. **Start:** tell the AI "read GOAL.md, then tell me the next step."
2. **Decide:** add one line to section 6. A new decision goes below the old one, and the old one stays.
3. **Stop:** say "save where we are." The AI updates section 7.

**Loom warning:** changes you make by clicking in Loom live only in that browser. Press **Back up** in Loom to save them as a file.

## 6. Decisions

| Decision | By | State |
|---|---|---|
| Goal is an addictive game with accurate science | You | Settled |
| Measles was an example. It is parked | You | Settled |
| Chemistry, characters and gameplay come first | You | Settled |
| Rename stone everywhere | You | Settled |
| Yeast brews the flask. Yeast as crew waits | You | Settled |
| "X vs Y" is a tension on an axis, and can be a thread too | You | Settled |
| Biochemistry is a two-way bridge | You | Settled |
| The test is the second bridge | Claude's proposal | **Open** |
| Hide the measles world, or relabel it "Virus [RNA]" | In the prompt you chose: hide for now | Settled for this level |
| Ethylene near 170 °C with acid | Terminal Claude's critique: confirmed | Settled |
| Ether near 140 °C with acid | Critique: still needs a source. Game shows no temperatures. | **Open** |
| Player sees "Aether". Recipe card says diethyl ether | Claude's proposal | **Open** |
| Intro: one question at the start, the other two during play | Claude's proposal | **Open** |
| Stop asking how it feels. Decide, build, test, report | You | Settled |

## 7. Canon: keep these

**Story (you decided)**
- First screen: Where was I? What am I missing? What was I looking for? *You said this screen needs fixing. The new wording is open.*
- The climb: fragment, cell, plant, animal, human. Animal and human come after level 1.
- Befriend or devour is the core choice. Light or dark grows from small choices.
- The Epicenter: return any time and reset your intent. Your world stays.
- The ten designed characters. Reuse them. Five walk today, so perfect those first.

**Look**
- One strong light with haze. A small figure against a huge landmark. Few colors. Small things always moving.
- Three looks: 3D, anime, sketch. All three must work.
- No flashing. Original names, art and scenes.

## 8. Where we are

*24 December 2026, evening. Replaces the earlier version of this section.*

**Reported done by the game Claude, not checked here:** vapor, first ten minutes, intro timing, island. Timing gains are a rough signal, because the test script changed along with the game.

**Built by the game Claude, script-tested, a person has yet to play them:** change 3, the intro. Changes 11 and 12: every friend helps in a fight or brings carbon, and a beaten creature stays calm while you choose.
- **Live now** (same files in `ETHYLENE VEIL/the-rise-live`), joined with 11 and 12: New Game starts play at once, and "Where was I?" is one line that fades. Land choice is in Options. The first home asks "Who am I?" with portraits, then "What was I looking for?".
- "What am I missing?" is the first goal: three lights in the world. A person brings a friend. A piece brings carbon. A reason brings a hidden power.
- "What was I looking for?" is asked at the first home. Truth shows every treasure. Healing makes home heal and bloom. Freedom makes you faster. Connection makes room for one more friend.
- Old saves load. The four effects are Claude's and wait for your yes.

**Live, 24 December, night:** first choices can be undone. Z changes the light until its goal is finished. "What was I looking for?" changes at home, any time.
- Three autonomous testers (start, friends, chemistry) played by script. Fixed: free powers and carbon from undoing, a lost "A person" goal, Escape in the name box, panels that took no clicks, friends chasing a freed creature, endless heart crystals from one elder, an elder lost on reload, a flask wasted at full carbon.
- Science lines were judged from the tester's own knowledge, without sources. The Gatekeeper fight, larger crews and friends with jobs were not tested.
- Test kit kept in `ETHYLENE VEIL/the-rise-tests`. Read its README first.

**Live, 24 December, late:** save fixes, and one flask with two heats near the start. Script-tested in three lands. A person has yet to play it.

**Live, 24 December, night:** levels, story, home, friends, map, quartz and mushrooms. See [LEVELS_AND_TEAM.md](LEVELS_AND_TEAM.md).

**Next, in order**
1. **Quartz.** Change 13: it shrinks as you hit it, then grows back.
2. **Fair test.** Old and new build, same final script. Report each run.
3. **Screenshots:** the intro in all three looks is done, in The Rise thread.
4. **Five strangers play.** Three brewing a second Aether unasked is the bar.
5. **DNA:** one plasmid that spreads while you explore.

**Parked:** measles, yeast as crew, letter change, new worlds, animal and human stages.

**Story and the sixteen-change list:** [STORY_AND_CHANGES.md](STORY_AND_CHANGES.md). Its order wins if the two differ.

**Start a new session with:** "Read GOAL.md and STORY_AND_CHANGES.md. Do the change marked Next. Then stop."
