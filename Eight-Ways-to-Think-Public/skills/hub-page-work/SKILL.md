---
name: "hub-page-work"
description: "Use when building, changing, reviewing or handing off a personal hub page or prototype. Holds the project's rules, its delivery checks and when to use helpers."
---

# Hub page work

Use this together with steady-cognitive-workflow. That skill covers how to work. This one covers what is specific to hub pages.

## Start
1. Read the newest handoff the person provides. It overrides this file on current status.
2. Edit the newest version of the page. Don't start over or add another visualization unless asked.
3. Say which snapshot date the records come from.

## Order of importance
Do, then store, then return. Only then visualize.

## Limits
- Don't change the person's own folders without the person's approval in this conversation.
- Don't open restricted folders or sources, and avoid commands that would.
- No private information about other people.
- Prototype pages have real records inside them. Never put one in a public repo or an anonymous project.

## What things are comes before how they connect
- Before drawing, matching or comparing anything, show what each project is to the person: its bucket, its packets, and what it is connected to. Use only what they recorded or said. If it isn't known, leave it blank for them to fill in. Never guess it.
- Keep three relations apart, and never use one word or one line for all of them:
  - **belongs to:** its bucket or packet
  - **feeds:** one really uses the other
  - **resembles:** they only look or ask alike
- A resemblance is never drawn or worded as a connection. It is a question for the person.
- If two projects are in different buckets, say so first. Sharing no hub is evidence of a difference, not a hidden discovery.
- When the person rejects a link, keep their exact words, don't suggest it again, and recheck the other links for the same mistake.

## Records
- Use only the records. If you are guessing, say so.
- Suggested stays suggested. Staged stays unconfirmed.
- Don't invent a status, layer, priority, next step or link.
- Show every connection between two records separately, each with its reason. Collapse them only in exploration mode, and only if they can be reopened.
- No fixed center.
- Exploration mode hides requests, next checks and return points.

## Design and tone
- No generic dashboards or familiar AI styling.
- No psychology citations or wellness advice.
- Keep features that already work.

## Before delivering a page
Test in a real browser:
1. No script errors and no network requests.
2. The changed feature works from start to finish.
3. Finished and unfinished text survive a reload.
4. Writing in two windows never silently erases either one.
5. Undo restores exactly what was there.
6. Writing saved by the previous version appears in the new one.
7. Nothing runs off the page at 390, 768 and 1440 pixels wide.
8. The main actions work from the keyboard.

Losing any writing blocks delivery. Name every browser and check that was not tested.

## Helpers
The main Claude does the building. Use a helper only when it is installed and the change calls for it:
- **page-tester:** after a change to saving, undo, editing or layout.
- **records-checker:** after a change to records, connections, counts or claims, and before sharing a file.

Skip both for wording or color changes. If they are not installed, do the same checks yourself and say so.

Give a helper the exact file paths, what changed and the previous version. It cannot see this conversation. Fix what it finds, then have it recheck only the failures.

## Deliver
Return one HTML file with a new version number, what changed, and what was not tested.
