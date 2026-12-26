# Formatting course notes

Read the relevant guide for [[course-readme|course homepages]], [[lecture|lectures]],
[[assignment|assignments]], [[exam|exams]] or [[conversion|converting source files]].

## Files and navigation

- Give each document a named file, such as `lecture-04.md`. Use `index.md` for
  collections and `README.md` for courses and code projects.
- Preserve course order, numbering gaps and required project layouts. Group
  related material under a hub that reflects the course's units, labs or weeks.
- Keep figures in the nearest `assets/` as `<note>-figNN.<ext>`. Put only shared
  figures in the course-level `assets/`. Follow the [[diagrams|diagram guide]]
  when drawing or replacing a figure.
- Keep notes reachable from the course homepage. Twiki generates course
  sections and numbered lecture tables from frontmatter.

## Links

Use wikilinks for notes and figures and Markdown links for external sources.
Qualify ambiguous names and all `index` links with the course path, as in
`[[fa26-cs577/lectures/index|Lectures]]`.

Link concepts and exercises where readers use them. Link to a heading or embed
a section instead of copying it. Twiki provides page navigation and outlines.
Skip navigation strips, related-links lists and handwritten tables of contents.
Preserve original tables of contents and indexes. Keep useful external links
until you verify a local equivalent.

Check destinations, including headings and figures. Update incoming links and
asset references in the same change as a move or rename.

## Writing

- Use one H1. Twiki supplies it from `title` on generated indexes and numbered
  lectures. Ordinary notes can keep a fuller heading than their section title.
- Explain the reasoning and show worked steps. Use nested headings, fenced code
  with a language, and LaTeX for math. Escape dollar signs in prices (`\$5`).
- Give callouts specific titles. Use `[!info]` for definitions, `[!example]`
  for worked examples and `[!warning]` for pitfalls.
- Preserve source content, requirements, personal work, citations and licenses.
  Omit upload names, local paths and recording export titles. Keep filenames
  required by coursework or working links.

## Frontmatter and notes

Use flat YAML. Omit unknown or empty fields.

```yaml
---
title: Fall 2026 Midterm 2
description: "Practice reductions and approximation proofs with instructor solutions."
sources:
  - "Fall 2026 Midterm 2, instructor key"
answer_source: instructor
---
```

- Give authored notes a short plain-text `description`. Twiki shows it below
  the title and in indexes. Avoid spoilers and start the body with the material.
- List `sources` as URLs, quoted wikilinks or quoted citations, even for one
  source. Twiki displays them at the end. Keep required credits, licenses and
  specific citations visible where they apply.
- Set `answer_source` to `instructor` for course keys or `study` for added
  solutions. For both, use `mixed` and label each answer. Omit it on pages
  without answers.
- Put page-wide caveats in a final `## Notes` section. Put local corrections,
  reconstructed prompts and changed assumptions beside the affected material.
  Keep processing details in private review reports.

## Questions and answers

Preserve question wording, numbering, parts, points and assumptions. Use
`## Question N` or the source's term, with subheadings for parts. Keep choices
unmarked (`- [ ]` or `- **(A)**`). Use neutral headings for mixed practice.

Combine matching questions and keys. When an answer is available, put the
result, reasoning and figures inside a collapsed `> [!success]- Answer`
callout. Label instructor and study solutions where the distinction matters.
Questions can stand alone without answers.

Keep versions and personal submissions distinct. Store personal grades and
feedback privately. A score alone does not establish a correct answer.
