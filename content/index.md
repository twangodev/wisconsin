# wisconsin

<div class="badges">
    <img src="https://img.shields.io/badge/Obsidian-compatible-7C3AED?logo=obsidian" alt="Obsidian Badge" height="20">
    <img src="https://img.shields.io/github/actions/workflow/status/twangodev/wisconsin/svelte.yml" alt="GitHub Actions Workflow Status" height="20">
    <img src="https://img.shields.io/github/license/twangodev/wisconsin" alt="GitHub License" height="20">
</div>

My course notes, assignments, and study guides from UW–Madison. By [James](https://twango.dev).

<!-- check-links-ignore-next-line -->
Browse at [wisconsin.twango.dev](https://wisconsin.twango.dev), or open `content/` in Obsidian.

![[course-log#Courses]]

## Development

Run these commands from the repository root. You need read access to the course
submodules in `content/`.

```sh
git submodule update --init --recursive
bun install --frozen-lockfile
bun run dev
```

---

Personal project, not affiliated with UW–Madison.
