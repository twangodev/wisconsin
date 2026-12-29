# Lectures

Keep one named file per lecture in `lectures/`. Preserve paths, numbering and gaps.

## Lecture index

Use `lectures/index.md` for the [[course-readme|course section]].

```yaml
---
title: Lectures
logo: presentation
layout: lectures
section: 1
description: "Explore web, mobile and voice interfaces."
---
```

Twiki lists numbered sibling lectures in order. Keep one sequence and avoid
duplicating the table. Link unnumbered sessions and supplements below it or
from another hub. Keep schedule caveats and resources in notes or course details.

## Lecture notes

```yaml
---
title: Accessibility
type: lecture
number: 14
description: "Test a sign-up form with a keyboard and screen reader."
tags: [universal-design, wcag, assistive-technology]
date: 2026-03-05
---
```

- Use the topic as `title` and the original integer as `number`. Twiki adds
  the numbered heading. Start with the explanation or an H2.
- Keep combined meetings together and identify the range. Never invent numbers.
- Include a concrete recap and a few topic tags. Twiki skips the title and
  `lecture` when linking tags.
- Reserve `date` for confirmed dates. Use `inferred_date` for estimates and
  `scheduled_date` for calendar dates. Both leave the table date blank.

## Writing and review

Use slides for structure and figures, recordings for explanations. Combine
them into one note. Drop repeated reveals and transcript filler. Keep key
assumptions, restrictions, counterexamples and worked steps. Walk through
an example and link to a relevant exercise. Preserve assigned questions and
credit supplied answers. Include logistics only where they matter.
