# Course homepage

Twiki builds the course menu from section metadata. Use the official course
title in `README.md` and omit `term` for training without a semester.
For local books, link each book’s index in the `books` property so readers
can open it from Obsidian’s Properties view.

```yaml
---
title: "CS 571: Building User Interfaces"
layout: course
term: Spring 2026
books:
  - "[[sp26-cs571/textbook/index|Eloquent JavaScript]]"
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
Give a child note its own `section` only if it belongs on the course homepage.

## Folder order

Keep existing Obsidian directories. Tables can pair deadlines with lectures,
but only lists set the order of the sidebar and Previous/Next links here.

- For a reading list, add `navOrder: links` to `index.md` or `README.md`. Start
  each top-level bullet or numbered item with a wikilink to a sibling note
  or a child folder’s index. The first occurrence sets its position.
- For a list needed only on the site, use `layout: collection` instead. Twiki
  lists sibling notes and immediate child indexes by `order`, then `number`,
  then label. Keep useful prose and heading targets. Skip a second list in
  the body.

## Access and links

- Keep required attribution and license notices visible. Put schedules,
  grading, policies and personal material on private pages. Locked outlines
  still show titles, headings and tags. Keep personal details out of these.
- Check `publish.yaml`. Most courses publish only the homepage. Without a
  policy the course stays private. A section number does not grant access.
  Preserve reviewed exceptions and check both full and public views after changes.
- Twiki groups the homepage catalog by semester using folder prefixes such
  as `fa26-` and `sp26-`. Folders without a semester appear under Training.
- Add each course once to `content/course-log.md` for Obsidian. Keep semesters
  newest first, include full titles and cross-listings, and list training last.
