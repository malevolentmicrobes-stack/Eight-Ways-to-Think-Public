# MAP.md template

Copy this to `~/NOTES/MAP.md`, then fill it in by replacing the example rows. Keep it short: it's an index, not a store.

```markdown
---
type: map
updated: YYYY-MM-DD
---

# Map

## Entry points
| Request sounds like | Start node | Walk |
|---|---|---|
| revise / fix / update slides | [[<slides node>]] | slides-revision |
| handout or one-page sheet | [[<slides node>]] | handout-build |
| expert claim, figure or rule | [[fact-verification]] | fact-check |
| paper, report or poster | [[<project node>]] | research-writing |
| app, code, widget | [[<project node>]] | build-fix |
| brainstorm, "what if", formula, framework | [[ideas-inbox]] | exploration |

## Nodes
| Node | Aliases | Location | Status |
|---|---|---|---|
| [[tide-pool-survey]] | the shells one, shore survey | PROJECTS/tide-pool/ | active |
| [[kite-workshop]] | kites, the frame one | PROJECTS/kite/ | active |
| … | … | … | … |

## Walks
- **slides-revision:** node → corrections/<node> → guidance/slides-format → guidance/figure-preservation → guidance/fact-verification (if claims change) → work file
- **handout-build:** node → guidance/handout-format → corrections/<node> → work file
- **fact-check:** guidance/fact-verification → current primary sources
- **research-writing:** node → corrections/<node> → decisions → work file
- **build-fix:** node → corrections/<node> → project STATUS → code
- **exploration:** ideas-inbox → linked nodes → (no hard constraints; prototype when informative)

## Return points
| Node | Last stopped at | Next action |
|---|---|---|
| … | … | … |
```

Folder convention (suggested; keep whatever structure already exists):

```
COMMAND/MAP.md
COMMAND/packets/guidance/
COMMAND/packets/corrections/
COMMAND/packets/preferences/
COMMAND/packets/work/
```
