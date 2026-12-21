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

Run MinerU Kit from the repository root. The standalone `tools/conversion`
project has its own `uv.lock` and works without the course submodules.
Leave `UV_PROJECT_ENVIRONMENT` unset so uv uses `tools/conversion/.venv`
and leaves the root `.venv` untouched.

```sh
export MINERU_DEVICE_MODE=cuda MINERU_MODEL_SMALL_BACKEND=torch MINERU_MODEL_VLM_ENGINE=vllm
uv run --project tools/conversion --locked python -c 'import torch; print(torch.cuda.get_device_name())'
uv run --project tools/conversion --locked mineru-kit parse input.pdf -f zip -o /tmp/input.zip
```

Use `-p 1-10` to select pages. For scratch files inside the checkout, use
`tools/conversion/output/`, which Git ignores. Each ZIP contains `markdown.md`
and its own `images/` directory. Extract each archive separately and give
same-named inputs unique stems before batching.

For repeated batches, share one vLLM server on a trusted machine. Starting
two engines on the same GPU at once can disrupt memory profiling. Wait for
any standalone conversion to finish, then start the server in the same shell
as the CUDA settings above. Keep it on loopback and use a fresh session key.

```sh
export MINERU_MODEL_VLM_API_KEY="$(openssl rand -hex 32)"
VLLM_API_KEY="$MINERU_MODEL_VLM_API_KEY" VLLM_HOST_IP=127.0.0.1 \
  uv run --project tools/conversion --locked mineru-kit vlm-server \
    --engine vllm --host 127.0.0.1 --port 30000 --allowed-origins '[]' &
server_pid=$!
```

Wait for `Application startup complete`. Point each batch at the local server
and stop it after the last batch.

```sh
MINERU_MODEL_VLM_SERVER_URL=http://127.0.0.1:30000 \
  uv run --project tools/conversion --locked mineru-kit parse first.pdf second.pdf -f zip -o /tmp/batch/
kill "$server_pid"
unset MINERU_MODEL_VLM_API_KEY
```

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
