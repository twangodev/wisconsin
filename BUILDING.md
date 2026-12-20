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

## Python workspace

Local [document conversion](formatting/conversion.md) and six CS 544 and CS 639
projects share the root `uv.lock`. Initialize the course submodules before
updating dependencies. Run uv from the repository root on Linux with Python
3.13. The site build does not install the Python workspace.

```sh
uv lock --check
uv audit --locked
```

CI checks the lockfile after the recursive checkout alongside link validation.
When upgrading MinerU, test a PDF and a batch on CUDA before committing the
updated lockfile. The `full` extra supplies vLLM for both workflows.
