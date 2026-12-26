# Wisconsin

Each course under `content/` is a Git submodule. Work on one course per agent.
Commit course changes first, then update the parent pointer.

## Course notes

- Read the [formatting guide](formatting/README.md) and the relevant content
  guide before writing. Follow the [conversion guide](formatting/conversion.md)
  for binary inputs.
- Use the [diagram guide](formatting/diagrams.md) for every imported figure.
- Write Obsidian-compatible Markdown. Keep every note reachable from its course
  README and link related material where it helps.
- Rewrite or merge notes as needed. Preserve personal work, grades, reflections
  and todos.
- Check changed equations, questions, choices and diagrams against the source.
  Report gaps and validation limits to the user. Keep processing details out of notes.

## Tooling

- Verify GPU access and select CUDA explicitly when supported. If the sandbox
  blocks access, retry with the required permissions. Never silently switch to CPU.
- Run uv from the repository root. Leave `.python-version` and course
  `pyproject.toml` files alone. Keep conversion and inference separate from coursework.
- Before committing site configuration or publishing changes, both
  `bun run check:links` and `bun run build` must pass.
- Keep GitHub Actions declarative. Use single-line commands and no multiline
  YAML block scalars. Shared publishing logic, engine tests and type checks
  belong in [Twiki](https://github.com/twangodev/twiki). Treat `build/twiki/` as generated.
