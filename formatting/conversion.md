# Converting course material

- **Text-heavy PDFs** — Extract with MinerU, then check against the original.
  Split textbooks into chapters such as `textbook/ch-01.md`.
- **Slides, scans and handwriting** — Read pages visually and synthesize the
  material. Use MinerU to extract figures when useful.
- **Audio** — Transcribe with [cohere-transcribe-cli](https://github.com/twangodev/cohere-transcribe-cli).
  Use the transcript to write [[lecture|lecture notes]].

```sh
uvx --from cohere-transcribe-cli cohere recording.m4a -o recording.txt
```

## Local PDF conversion

Run from the repository root on Linux x86-64 with uv and an NVIDIA GPU.
The first run downloads dependencies and model weights. Course submodules
are optional.

```sh
tools/convert input.pdf -o /tmp/input.zip
tools/convert input.pdf -p 1-10 -o /tmp/first-pages.zip
tools/convert first.pdf second.pdf -o /tmp/batch/
```

Batch files with distinct stems to share one local vLLM server. Run one
batch per GPU. The server binds to loopback with a fresh key and stops
after the batch. Use a trusted machine.

Extract each ZIP separately to keep `markdown.md` with its figures. Use
`-f markdown` for text only or `--tier advanced` for more detailed parsing.
Git ignores scratch files in `tools/conversion/output/`.

Keep MinerU in `tools/conversion` and vLLM in `tools/inference`, each with
its own Python version and lockfile. When upgrading, keep `mineru-vl-utils`
compatible across both. Before committing an upgrade, test one PDF and a
batch on CUDA and compare equations, tables and figures with the originals.

## Filing and review

1. Merge the material into existing notes where possible. Replace old binary
   embeds. Preserve personal remarks, attribution and required course files.
2. Identify sources by title, author, date or page range using the
   [[README#Frontmatter and notes|shared format]]. Remove filename-only source
   labels and import columns. Mark dates inferred from filenames as estimates.
3. Check every source figure, including any the extraction missed. Follow the
   [[diagrams|diagram guide]] to decide what to keep or redraw. Keep only
   referenced figures from the extraction.
4. Fix links, OCR errors, headings and code fences. Check that the note is
   reachable. Compare wording, choices and math with the original. Distinguish
   source errors from corrections and student work from instructor keys and
   added solutions. Keep unresolved caveats by the passage.
5. Review long documents in sections. Record pages checked and remaining
   gaps privately. Retain originals until review is complete.

After review, delete unused source binaries. Keep referenced figures, files
used by course code and printable PDFs of existing notes. Place printable copies
beside the Markdown and link them with `Printable version: [[cheatsheet.pdf]]`.
