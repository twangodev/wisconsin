# Converting binaries

Binaries (PDFs, slides, scans, audio) become markdown, get reviewed, then the
binary is deleted. Two exceptions:

- **Functional binaries** course code uses (jars, datasets, sprites, build
  files) are not content — leave them.
- **Print artifacts**: a PDF that is the printable rendering of a markdown
  note that already exists (exam cheatsheets, reference sheets meant to be
  printed) is kept next to its note and linked from it
  (`Printable version: [[cheatsheet.pdf]]`). The markdown stays the source of
  truth; never delete the PDF, never treat it as unconverted content.

## Routing: pick the right path

- **Text-dense documents** (specs, handouts, exams, textbook chapters):
  mineru → Claude touch-up. Faithful, fast, extracts figures.
- **Slide decks, sparse/visual pages, heavy handwriting**: Claude reads the
  PDF directly (≤20 pages per pass) and writes proper notes. Mineru output on
  slides is fragmented — don't file it as-is.
- **Figures either way:** Claude can't crop images out of a page. When a
  Claude-read document has diagrams worth keeping, also run mineru on it
  purely as a figure extractor and pull the crops from its `images/`.
- **Audio:** use [cohere-transcribe-cli](https://github.com/twangodev/cohere-transcribe-cli):
  `uvx --from cohere-transcribe-cli cohere recording.m4a -o recording.txt`.
  Transcripts are raw material, not output — see [[lecture]] for synthesis.
- **Textbooks:** convert, one file per chapter (`textbook/ch-NN.md`). Never
  file a whole book as one note.

## Tools

For a persistent audio CLI install, run `uv tool install cohere-transcribe-cli`,
then `cohere recording.m4a -o recording.txt`.

### Local PDF conversion

Run `tools/convert` from the repository root on Linux x86-64 with uv and an
NVIDIA GPU. The first run installs the locked dependencies, downloads model
weights, and may spend several minutes compiling GPU kernels. Course submodules
are optional. The command checks CUDA, starts a local vLLM server for MinerU,
and shuts it down after the last file.

```sh
tools/convert input.pdf -o /tmp/input.zip
tools/convert input.pdf -p 1-10 -o /tmp/first-pages.zip
tools/convert first.pdf second.pdf -o /tmp/batch/
```

Batch files together to share startup time. Give same-named inputs unique
stems and run one batch per GPU at a time. Use a trusted machine. The server
binds to loopback and uses a fresh API key for each run.

ZIP is the default. Extract each archive separately to keep `markdown.md`
with its referenced figures. Use `-f markdown` for text alone or
`--tier advanced` for more detailed parsing. For scratch files inside the
checkout, use `tools/conversion/output/`, which Git ignores.

## From raw output to filed content

Keep only the Markdown and the figures it references from each archive.

### Source identification

Identify sources by descriptive title, author, lecture date, or page range.
Follow the [[README#Frontmatter and notes|shared frontmatter and notes format]].
Keep original upload filenames, local filesystem paths, and recording export
titles out of note titles, frontmatter, body text, and indexes.
Remove filename-only `Source:` / `Legacy source:` entries and imported-file
columns when merging existing material. Conversion filenames belong in scratch
output, logs, or private import manifests.

Preserve bibliographic citations, author credits, license notices, and useful
review caveats. Keep filenames that are actual course content (code examples,
datasets, required submissions), working asset/download links, and printable
artifact links. A date inferred from an input filename may be retained, but
identify it as inferred without reproducing the filename.

### Filing steps

1. Place the markdown per the relevant formatting spec. If a note for this
   content already exists (e.g. `![[lecture.pdf]]` embedded in old notes),
   **merge** — the converted content replaces the embed, the rewrite
   supersedes the old note, personal remarks carry over.
2. Move referenced figures to the per-directory `assets/`, renamed
   `<doc>-figNN.<ext>`; rewrite the links. (Renaming any file means rewriting
   every reference in the same commit — and wikilinks may contain spaces, so
   search thoroughly, don't trust one grep pattern.)
3. Fix OCR artifacts: tag untagged ` ```txt ` fences with the real language,
   rejoin split ligatures ("fi ve"), convert `●`/`○` glyphs to `-` lists,
   repair flat heading hierarchy.
4. Check that the new note is reachable from the [[course-readme|course homepage]].
   Give numbered lectures their [[lecture|lecture metadata]]. Link other notes
   from their collection hub and add useful cross-links where the topic comes up.
5. Review against the original, then delete the binary.

### Review acceptance

- Compare changed mathematics, question wording, options, and diagram
  relationships against the source. A successful math render or an existing
  link target does not establish correctness.
- When the source contains an error, distinguish the original claim from the
  correction. Keep student work, instructor keys, and newly worked answers
  identifiable as such.
- Consolidate generic conversion history in private review reports. Retain
  attribution and specific unresolved caveats beside the affected passage;
  removing boilerplate must not imply that an unreviewed document was verified.
- Verify the actual destination of every new or changed link. Qualify ambiguous
  wikilinks with the course path so a same-named note in another course cannot
  receive the link.
- Record the source pages and coverage reviewed in the private report. Review
  long documents in sections and retain originals while any review remains open.
