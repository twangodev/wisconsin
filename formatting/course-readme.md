# Course homepage

Follow the [[README|general formatting standard]]. The course's `README.md`
is the starting point for every note. Twiki builds the section list on the site.
A typical homepage contains only this frontmatter.

```yaml
---
title: "CS 571: Building User Interfaces"
layout: course
term: Spring 2026
---
```

Use the official course title. Leave out `term` for training without a semester.
Keep any required attribution, license notice, or other mandatory credit visible.

## Choosing sections

Give each section's destination a short title, a unique positive integer
`section`, and a one-sentence `description`. Lower numbers appear first.
Twiki finds marked pages at any depth in the course, including standalone
notes and nested collection hubs. Readers see descriptions for pages they can
open. An example homework hub starts like this.

```markdown
---
title: Homework
section: 2
description: "Match each assignment to its lectures, due date, and submission instructions."
---

# Homework
```

Start with the material students return to most often. Use a
[[lecture|generated lecture table]] for numbered lectures. Keep units, weeks,
performances, and labs recognizable in courses organized around them. Group
related assignments under a shared hub. Keep deadlines, readings, and
instructions next to the items they describe.

## Access and links

Course homepages are public. Keep schedules, grades, policies, and personal
material on the appropriate private pages. The site's locked outlines expose
titles, headings, and topic tags. Keep personal information out of those
fields. Move useful links from an older homepage into a section or course
details before removing its manual directory. Keep existing links and heading
targets working.

Most courses list only the root `README.md` in `publish.yaml`. Check the
course's actual policy and preserve reviewed exceptions. Without a policy,
Twiki keeps the course private. Adding a section leaves access unchanged.
Check the full view and the public view after changing access.

List each course once in the catalog under its semester, newest semester first.
Keep training without a semester separate.
