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

Run uv from the repository root. The coursework workspace uses Python 3.13
and shares `uv.lock` across six CS 544 and CS 639 projects and Ruff. Initialize
those course submodules before checking or updating the root lockfile.

[PDF conversion](formatting/conversion.md#local-pdf-conversion) runs on Linux
x86-64 without course submodules. MinerU uses Python 3.13 and the `torch` extra.
The local vLLM server uses Python 3.11 so it can install a patched setuptools
version. Each project has its own lockfile and virtual environment.

```sh
uv lock --check
uv audit --locked
uv lock --project tools/conversion --check
uv audit --project tools/conversion --locked
uv lock --project tools/inference --check
uv audit --project tools/inference --locked
```

CI checks and audits all three projects on pushes to main, pull requests,
manual runs, and weekly. Audits run independently of link caching and deployment.
Scheduled runs only audit Python. Building the site installs no Python project.

When upgrading either tool, keep `mineru-vl-utils` compatible across both
environments. Before committing, test a single PDF and a batch on CUDA.
Compare equations, tables, and linked figures against the original documents.
