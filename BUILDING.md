# Run the site locally

You need Bun 1.4+, Node 22.12+ and read access to the course submodules.
Run these commands from the repository root.

```sh
git submodule update --init --recursive
bun install --frozen-lockfile
bun run dev
```

## Check and publish

- `bun run check:links` needs Lychee 0.24.2 on `PATH` or `LYCHEE` set to its executable.
- `bun run build` builds for Cloudflare. Uncached worksheet previews need R,
  knitr and car.
- `bun run preview` serves the build locally.
- `bun run deploy` uploads the existing build using Cloudflare credentials
  from the environment.

GitHub Actions deploys pushes to `main` independently of the link check.
When upgrading Twiki, update [the package](package.json) and
[the builder image](.github/workflows/svelte.yml) together.
Remove the [Bun patch](patches/twiki-0.19.0.patch) and its `patchedDependencies`
entry once the release includes ordered license notices (Twiki `f472043`).
