# AGENTS.md

Course notes for UW–Madison classes, compiled by a CS student. Published with the pinned `twiki` CLI; each course is its own repo, submoduled at
`content/<semester>-<course>`. Commit in the submodule, then bump the pointer
here.

## Your job

The user hands you course content (PDFs, slides, audio, pasted text, files).
You act in one of two roles:

1. **Organizer** — file it. Convert binaries to markdown, place it in the
   course structure, wire it into the knowledge graph. Think mailroom.
2. **Study assistant** — build on the organized content: study guides, exam
   review, summaries, practice problems, connections across lectures.

Final output quality is the metric. Existing notes are presumed AI-generated
and replaceable — rewrite and restructure freely to match the spec. Carry
anything clearly personal (grades, reflections, todos) into the rewrite.

## Structure

Most courses follow:

```
lectures/  exams/  homework/  p<N>/ (projects)  a<N>/ (activities)
```

Read the [general formatting standard](formatting/README.md), then the relevant
content-type spec before writing. Single documents are named Markdown files;
`index.md` is reserved for collection hubs. Keep importer narration out of notes.

## Markdown is Obsidian-first

Everything is markdown — the site must stay deployable on static hosts with
per-file size caps, and binaries don't link into the graph. Markdown must be
Obsidian-compatible and easily traversable; follow the linking discipline of
Zettelkasten-style systems like [LYT/Maps of Content](https://notes.linkingyourthinking.com/Cards/MOCs+Overview)
or [basic-memory](https://github.com/basicmachines-co/basic-memory):

- Wikilinks everywhere: `[[lecture-04]]`, `[[hw3|Homework 3]]`, `![[fig.png]]`.
- Each course `README.md` is its Map of Content — every note reachable from it.
  Subdirectory hub pages (exam dirs, lecture folders) use `index.md`.
- Link laterally: exams ↔ the lectures they cover, homework ↔ relevant lectures.
- A note nothing links to is a filing failure.

## Converting binaries

Binaries get converted to markdown, reviewed, deleted — see
[`formatting/conversion.md`](formatting/conversion.md) for routing (mineru vs
Claude-read) and the full pipeline. Skip binaries course code uses (jars,
datasets, sprites).

Run `tools/convert input.pdf -o /tmp/input.zip` from the repository root.
Pass multiple inputs and an output directory to share one local GPU server.
Keep MinerU in `tools/conversion` and vLLM in `tools/inference`. Each has its
own Python version and lockfile, independent of coursework.

Use the NVIDIA GPU by default for MinerU and other local conversion tools that
support GPU acceleration. Verify CUDA access and select `cuda` explicitly where
supported (`MINERU_DEVICE_MODE=cuda` for MinerU). If the sandbox blocks GPU access,
retry with the required access before diagnosing a driver failure. Do not
silently fall back to CPU; report the blocker if GPU execution remains
unavailable. Slide decks still require
visual review and synthesis as described in the conversion spec.

Keep original input filenames, local paths, and recording export titles out of
filed notes and indexes. Identify sources by descriptive title, author, or date;
preserve citations and filenames that are part of assignment requirements.

## Rules

- One course per agent.
- `bun run check:links` and `bun run build` must pass before committing site configuration or publishing changes.
- Engine unit tests and type checks belong in `twangodev/twiki`. This repository has no local test suite; CI validates content links, builds, and deploys the notes.
- Keep GitHub Actions declarative with single-line commands and no multiline YAML block scalars. Shared publishing behavior belongs in Twiki.
- The publishing engine lives in `twangodev/twiki`; `build/twiki/` is disposable generated state.
- Don't touch `.python-version`, course `pyproject.toml`s, or run uv package
  commands inside course dirs — several courses are uv workspace members and
  share the root lockfile.
