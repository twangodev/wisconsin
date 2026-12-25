# Course homepage

Twiki builds the course menu from section metadata. Use the official course
title in `README.md` and omit `term` for training without a semester.

```yaml
---
title: "CS 571: Building User Interfaces"
layout: course
term: Spring 2026
---
```

## Choosing sections

Give each destination a short title, a unique positive `section` number and
a one-sentence description. Twiki finds pages at any depth and lists lower
numbers first. Start with the material students use most.

```yaml
---
title: Homework
section: 2
description: "Find due dates, submission instructions and lectures for each assignment."
---
```

Use a [[lecture|lecture table]] for numbered lectures. Preserve other course
groupings such as weeks or labs. Keep deadlines with the relevant work.
When replacing a manual directory, retain useful links and heading targets.

## Access and links

- Keep required attribution and license notices visible. Put schedules,
  grading, policies and personal material on private pages. Locked outlines
  still show titles, headings and tags. Keep personal details out of these.
- Check `publish.yaml`. Most courses publish only the homepage. Without a
  policy the course stays private. A section number does not grant access.
  Preserve reviewed exceptions and check both full and public views after changes.
- List the course once in the catalog under its semester, newest first.
  List training without a semester separately.
