# Packet templates

A packet is a bounded, self-contained unit. Every packet has a header that defines its applicability. Guidance applies only where `applies_to` matches.

## Common header

```yaml
---
type: work | guidance | correction | preference
id: <kebab-case, unique>
node: <node it belongs to, or "global">
scope: global | project:<node> | task
applies_to: [<request types or components>]
authority: canonical | working
links: ["[[node]]", "[[packet]]"]
supersedes: <id or none>
updated: YYYY-MM-DD
---
```

## Subtypes

### work: a bounded unit of work
```markdown
# <Deliverable>
**Objective:** <one line>
**Requirements:** <list>
**Decisions:** <settled choices, dated>
**Status / return point:** <where it stopped; next action>
**Files:** <paths>
```

### guidance: how to do a kind of task
```markdown
# <Function>, e.g. slide formatting
**Use when:** <conditions>
**Do:** <short list>
**Don't:** <short list>
**Example:** <one short before/after>
```

### correction: an error that must not recur
```markdown
# <Short name>
**Wrong:** <what was produced>
**Right:** <what it should be>
**Why:** <reason or source>
**First seen:** YYYY-MM-DD · **Recurrences:** <n>
**Reversed?** no
```
Corrections never get deleted. A reversal is a new entry that supersedes the old one.

### preference: how the person likes something done in a context
```markdown
# <Preference>
**Context:** <where it applies>
**Preference:** <stated wording>
**Source:** stated YYYY-MM-DD
```
A situational preference stays scoped to its context. It becomes global only on the person's explicit statement.
