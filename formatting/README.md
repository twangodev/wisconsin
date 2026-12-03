# General formatting

These rules apply to every course. Content-type specs add only their exceptions.

## Files and navigation

- One document, one named Markdown file: `lecture-04.md`, `quiz-03.md`,
  `practice-exam-1.md`. Never wrap a single document in a folder with `index.md`.
  Standalone navigation pages follow the same rule.
- Use folders for collections and working projects. `index.md` is a collection
  hub; course and code-project entry pages use `README.md`.
- Keep course numbering and required code layouts. Figures belong in the
  containing directory's `assets/`, named `<note>-figNN.<ext>`; use course-level
  assets only for genuinely shared figures.
- The course README links category hubs or individual notes. Hubs list their
  contents in course order. Every note must be reachable from the README;
  adding a note to an existing hub does not require duplicating its link there.
- When moving or merging a note, update every incoming link and asset reference.

## Writing

- Use one H1, nested headings, tagged code fences, and LaTeX math. Escape literal
  currency dollars (`\$5`).
- Preserve substantive source content, assignment requirements, citations,
  credits, licenses, and personal work. Keep submissions and grades identifiable.
- Keep original upload filenames, local paths, and recording export titles out
  of notes and indexes. Preserve filenames required by coursework and file links.

## Frontmatter and notes

Use flat YAML frontmatter for document-level attribution. Omit unknown or empty
fields. Start the Markdown body with the title and course content.

```markdown
---
title: Fall 2026 Midterm 2
sources:
  - https://example.edu/exams/midterm-2
answer_source: instructor
---

# Fall 2026 Midterm 2

<!-- Exam instructions and questions go here. -->

## Notes

- The booklet lists 120 minutes. The instructor announced 75 minutes for the sitting.
```

- `sources` is a list of plain URLs, quoted wikilinks, or quoted citations with
  the available title, author, and date. Use a list even for one source.
- `answer_source` is `instructor` for an instructor or course key, `study` for
  added study solutions, or `mixed` when both appear. Omit it on pages without
  answers. In a mixed set, identify the source on the individual answers.
- Add `## Notes` after the main content for page-wide details readers need, such
  as a conflicting time limit or a missing page. Omit the section when empty.
  Put corrections and caveats about a single question or figure beside it.
- Twiki displays `sources` and other custom frontmatter fields under Properties.
  Put standalone document attribution in `sources`. Keep required credits,
  licenses, citations for specific claims, and links used in course instructions
  where readers need them. Keep answer labels visible where the distinction
  matters.
- Keep conversion tools, access diagnostics, extraction history, and cleanup
  claims in private review reports.

## Questions and answers

- Quizzes, homework, discussions, and exams share the same study format: visible
  question, then a collapsed `> [!success]- Answer` callout when an answer exists.
  Filing a question does not require generating an answer.
- Preserve original numbering, parts, points, and assumptions. Use `## Question N`
  or the source's term, such as `Exercise N`, with subheadings for parts. Generated
  mixed practice uses neutral headings that do not reveal the technique.
- Give the result followed by its reasoning inside the answer callout, including
  worked figures. Keep choices unmarked: `- [ ]` or `- **(A)** ...`.
- Use the shared `answer_source` property for the page. Use a short callout label
  such as `Instructor solution` or `Study solution` when the distinction matters
  to readers. Identify reconstructed prompts and changed assumptions where they
  occur.
- Combine matching questions and keys into one study page. Keep distinct
  assessment versions and personal submissions identifiable; retain personal
  feedback and grades in private records. An awarded score does not verify an answer.

## Links

- Use wikilinks for local notes and figures, Markdown links for external sources.
  Qualify ambiguous targets and all `index` links with the course path, such as
  `[[fa26-cs577/lectures/index|Lectures]]`.
- Link related lectures, assignments, readings, and exams where the connection
  helps studying. Link to a heading or embed a section when reusing an explanation.
- Verify actual destinations, including headings and figures. Preserve useful
  external links until a verified local equivalent exists.

## Content-specific rules

- [[course-readme]] — course landing pages
- [[lecture]] — lectures and recordings
- [[assignment]] — assignments and code projects
- [[exam]] — exam collections and review material
- [[conversion]] — conversion tools and source review
