# Diagrams

Reuse editable diagrams. Redraw instructional figures when the license permits
adaptation and you can verify the details against the source. Keep the original
if labels or data are unclear. Never estimate missing values. If redistribution
rights are unclear, keep the figure private.

Preserve photos, screenshots, scans, handwriting, personal work and project
assets. Leave hints and solutions out of exercise diagrams unless the source
includes them.

## Mermaid

Use Mermaid for relationships and sequences when automatic layout keeps the
meaning clear. Let the reader's theme handle the colors.

```mermaid
flowchart LR
    A[Source code] -->|Compile| B[Object code] -->|Link| C[Executable]
```

## TikZ

Use TikZ for geometry, circuits, plots and graphs where placement matters.
The description after `tikz` supplies the alt text. Put package imports before
`\begin{document}`. Twiki renders the figure at build time. Obsidian can
preview it with TikZJax.

```tikz A directed edge from A to B has weight 3.
\begin{document}
\definecolor{ink}{HTML}{17324D}
\definecolor{block}{HTML}{E0F2FE}
\begin{tikzpicture}[ink, thick, vertex/.style={circle, draw, fill=block}]
  \node[vertex] (a) at (0,0) {$A$};
  \node[vertex] (b) at (3,0) {$B$};
  \draw[-latex] (a) -- node[above] {$3$} (b);
\end{tikzpicture}
\end{document}
```

## SVG

Use SVG for custom artwork, existing vectors and figures that must fit
inline or in a table. Keep shapes and text editable. Include a `viewBox`,
`title` and `desc`. Keep the file self-contained, without scripts, external
resources or embedded bitmaps.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 20">
  <title>One quarter</title>
  <desc>The first 30 of 120 units are shaded.</desc>
  <style>
    @media (prefers-color-scheme: dark) {
      .bar { fill: #203850 }
      .part { fill: #5be2df }
    }
  </style>
  <rect class="bar" width="120" height="20" fill="#e0f2fe"/>
  <rect class="part" width="30" height="20" fill="#087e83"/>
</svg>
```

Save the file in the nearest `assets/` folder. In a Markdown table, escape
the pipe in the embed, as in
`![[course/textbook/assets/fractions-fig01.svg\|One quarter]]`.

## Drawing style

| Role | Light | Dark |
| --- | --- | --- |
| Text and outlines | `#17324d` | `#e5eff8` |
| Connections and guides | `#52687c` | `#a3b8ca` |
| Nodes and blocks | `#e0f2fe` | `#203850` |
| Active path or output | `#087e83` | `#5be2df` |
| Background | `#ffffff` | `#1a1916` |

Keep one source for both themes. In TikZ, define only the light colors you
use. Twiki pairs the colors above and prints on white. In SVG, pair the
colors with `prefers-color-scheme`.

Use the accent sparingly. Preserve colors that distinguish states or that the
text names. For example, use red `#c23b32` and blue `#086ba8` for competing
paths, or yellow `#fff2ba` for a selection. Reinforce color with arrowheads,
line weights or a second outline.

For an SVG 600 units wide, start with 18-unit DejaVu Sans labels and 2-unit
strokes. Italicize variables and keep indices legible.

Clean up spacing and alignment. Leave clearance around labels and arrowheads.
Preserve positions, distances, scale, ordering and crossings whenever they
carry meaning.

## Review

From the repository root, check Mermaid and TikZ in one note by passing its
absolute path. This example checks the diagrams above.

```sh
bun run twiki exec -- run check:diagrams "$PWD/formatting/diagrams.md"
```

1. Render the figure in light and dark modes. At reading size, compare it with
   the original and surrounding text. Count nodes and edges. Check labels,
   signs, indices, arrowheads, crossings, highlights and contrast. Keep the
   original if you can't verify the redraw.
2. Preserve figure numbers, captions, credits, license terms and block IDs.
   Put a `^block-id` on its own line after a fenced diagram, separated by a
   blank line. Keep answer figures inside their answer callouts.
3. Update every reference before removing a replaced asset. If the file type
   changes, check that the course's `publish.yaml` still applies the same
   visibility and license.
