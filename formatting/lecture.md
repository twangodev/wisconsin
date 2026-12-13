# Lectures

Follow the [[README|general formatting standard]]. Keep each lecture in one
named file in `lectures/`. Preserve existing paths, numbering, and gaps.

## Lecture index

Use `lectures/index.md` for the collection hub. This example makes it the
first section of the [[course-readme|course homepage]].

```yaml
---
title: Lectures
layout: lectures
section: 1
description: "Follow the course from HTML and React to mobile apps, voice interfaces, and AI."
---
```

Twiki lists numbered sibling lectures in course order. Keep one continuous
sequence. Leave out manually linked rows, topic groupings, and headings that
repeat the generated table. Preserve useful schedule caveats and resource
links in the notes or course details. Link unnumbered sessions and supplements
from a suitable hub or a short continuation below the table.

## Lecture notes

```markdown
---
title: "Accessibility"
type: lecture
number: 14
description: "Follow a sign-up form from a hard-to-read error message to a design you can use with a keyboard or screen reader."
tags: [universal-design, wcag, assistive-technology]
date: 2026-03-05
sources:
  - "Kate Jensen, Accessibility lecture slides, Spring 2026"
---

## Finding the barrier

Try submitting the form without a mouse. Can you reach the error and tell
which field needs a correction?
```

- Write the topic alone in `title`. Twiki adds the numbered heading. Start
  the body with the explanation or an H2.
- Use the original lecture number as an integer. Keep a combined meeting in
  one note and identify the covered range. Never invent numbers for extra
  talks, readings, or meetings that lack them.
- Give each lecture a concrete one-sentence recap and a few topic tags.
  Twiki links those tags from the table, skipping `lecture` and the title.
- Use `date: YYYY-MM-DD` only for a confirmed date. Keep estimates in
  `inferred_date` and calendar-only dates in `scheduled_date`. Both leave the
  table date blank. Omit missing dates.

## Writing and review

When recordings and slides cover the same meeting, weave them into one note.
Use the recording for explanations and the slides for structure and figures.
Keep important assumptions, restrictions, counterexamples, and worked steps.
Walk through a representative example and link to a relevant exercise where a
reader can try the idea. Preserve the wording of assigned questions and the
source of any supplied answers.

Keep logistics where they matter. Avoid transcript dumps, repeated slide
reveals, padding, and invented recording details.
