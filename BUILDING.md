# Publishing the notes

The publishing engine lives in [twangodev/twiki](https://github.com/twangodev/twiki).
This repository owns course content, publication policies, site branding, and
Cloudflare resource configuration in `twiki.config.json`.

```sh
git submodule update --init --recursive
bun install --frozen-lockfile
bun run dev
bun run check:links
bun run build
bun run preview
```

Run these commands from the repository root. Use Bun 1.4+ and Node 22.12+, with
read access to the course submodules. The link check uses Lychee 0.24.2 from
`PATH` or the `LYCHEE` environment variable. Worksheet previews also need R,
knitr, and car when verified cached previews are unavailable. Twiki generates
engine state, build outputs, and caches under `build/twiki/`.

`bun run deploy` uploads the existing Cloudflare build using environment-provided
credentials. GitHub Actions validates content links independently of building and
deploying the notes; link failures do not block deployment. Engine unit tests and
type checks belong in `twangodev/twiki`.
When updating the pinned Twiki dependency, update the builder image in the GitHub
workflow to match and validate the resulting publication before deploying.

The content homepage remains `content/index.md`. Commit course edits in their
submodule before updating this repository's pointer.

## Python projects

Run uv from the repository root on Linux with Python 3.13. CI checks the
conversion lockfile before fetching course submodules and the coursework
lockfile afterward. The site build installs neither Python environment.

The root workspace shares `uv.lock` across six CS 544 and CS 639 projects and
Ruff. Initialize the course submodules before checking or updating this lockfile.

```sh
uv lock --check
uv audit --locked
```

[PDF conversion](formatting/conversion.md#local-pdf-conversion) uses its own
`tools/conversion/uv.lock` and works without the course submodules.

```sh
uv lock --project tools/conversion --check
uv audit --project tools/conversion --locked
```

When upgrading MinerU, test a PDF and a batch on CUDA before committing the
updated conversion lockfile. The `full` extra supplies vLLM for both workflows.
