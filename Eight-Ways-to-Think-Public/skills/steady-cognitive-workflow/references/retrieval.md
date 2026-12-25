# Retrieval and commit protocol

The loop: **Retrieve → Compare → Modify → Validate → Commit.**

## System roles (settled; don't reopen)

| Part | Role |
|---|---|
| The whole system | The overarching system: everything below |
| One chosen AI | Reasoning and coordination |
| A folder of Markdown notes | Canonical storage. Default location `~/NOTES/` |
| Claude memory | Working context and pointers to the notes folder; not canonical |
| Map (`MAP.md`) | Navigation: nodes, entry and return points, walks |
| Nodes | Stable reference points: projects, concepts, functions |
| Packets | Bounded units, by subtype: work, guidance, correction, preference |
| Links | `[[wikilinks]]` between nodes and packets, including cross-project links |
| Walks | Ordered retrieval paths for a type of request |
| This skill | Core behavior only |

Packet guidance applies only where its `applies_to` field matches. Packets are never universal hard rules.

## 1. Retrieve

**Reachability is a runtime check, not a prerequisite.** Try these in order and stop at the first that works:

1. **Local files** (a coding tool, or a desktop app with folder access): read `~/NOTES/MAP.md`.
2. **Connected storage** (e.g. Google Drive connector): search for `MAP.md` in the notes folder.
3. **Files attached to this chat, or Project knowledge.**
4. **Claude memory:** project files and pointers already in context.
5. **Standalone:** conversation only. Proceed; don't ask the person to explain the system.

Then:
- Find the request's node in the Map, using aliases and fuzzy names (e.g. "the shell slide" → Tide Pool Survey).
- Follow the Walk for that request type. If no Walk fits, use the default walk: node → its correction packets → its guidance packets → linked work.
- Load only the packets whose `applies_to` matches. Stop when more retrieval wouldn't change the output.
- A simple request needs no retrieval beyond what's already in context.

If retrieval was partial, say so in one line, e.g. "Notes not reachable from this session; worked from memory and this chat."

## 2. Compare

- Reconcile what you retrieved with the request and the conversation. The precedence is: the current request, then this task's corrections, then correction packets, then canonical packets, then working notes, then memory.
- When sources conflict and the decision is reversible, choose the best-supported version, note it in one line, and continue. Escalate only when a wrong choice would compromise correctness, authorization or safety, or can't be undone.
- Identify what must not change: approved content, prior decisions, formatting, figures.

## 3. Modify

- Change only what was requested. Edit existing work; don't regenerate it.
- Apply every correction that is in scope.

## 4. Validate

- Run the checks that apply (see the Skill's "Validate and finish" section).
- For revisions, compare against the prior version at the level of meaning: list the claims, figures and decisions before and after the change, and account for every one that was removed. Counts alone don't prove nothing was lost.
- Re-run every correction made so far in the task against the output.

## 5. Commit

Evaluate every correction for reuse automatically; the person shouldn't have to say "persist." Saying it is an optional override that forces a commit.

| Correction is… | Scope | Action |
|---|---|---|
| Specific to this deliverable | task | Apply it; no commit |
| Recurring, or stated as standing for a project | `project:<node>` | Write or update that project's correction packet if a write path exists |
| Stated as applying everywhere, or recurring across 2+ projects | global | **Flag** with the proposed packet text; commit only after the person approves |
| Ambiguous in scope | — | Use the narrowest scope that fits; never promote one correction to a universal rule |

Write paths:
- **Local notes (coding tool or desktop):** edit the packet file directly. Update `updated:` and keep the history line.
- **Connector storage:** the Drive connector may refuse to change files it didn't create. If it refuses, don't retry.
- **No write path:** put a compact **Pending commit** block (the packet text) at the end of the reply. Do this only for project-scope or global changes, not for routine task corrections.
- **Claude memory:** pointers and stated facts only, never packet contents. It follows memory's own rules.

Never claim a commit that didn't happen.
