# Diagrams

Use a `mermaid` fence for relationships or sequences when automatic layout
keeps the meaning clear. Let the reader's theme handle the colors.

Use a `tikz` fence for geometry, circuits and plots with math labels. Write
a short description after `tikz` on the opening line for alt text. Put package
imports before `\begin{document}` and finish with `\end{document}`. Twiki
renders the figure during the build. Obsidian can preview it with TikZJax.

Use SVG for custom drawings and existing vector artwork. Keep photographs
and screenshots in their original format. Preserve scans, handwriting,
project assets and figures whose details cannot be verified.

## Drawing style

| Role | Light | Dark |
| --- | --- | --- |
| Text and outlines | `#17324d` | `#e5eff8` |
| Connections and guides | `#52687c` | `#a3b8ca` |
| Nodes and blocks | `#e0f2fe` | `#203850` |
| Active path or output | `#087e83` | `#5be2df` |
| Background | `#ffffff` | `#1a1916` |

For TikZ, define only the light colors you use, for example
`\definecolor{ink}{HTML}{17324D}`. Twiki supplies the dark palette and
prints on white. Keep one source for both themes.

Use the accent sparingly. Preserve colors that distinguish states or that the
text names. For example, use red `#c23b32` and blue `#086ba8` for competing
paths, or yellow `#fff2ba` for a selection. Reinforce color with arrowheads,
line weights or a second outline.

Use plain SVG shapes and editable text. Include a `viewBox`, a short `title`
and a `desc` explaining the relationship. At 600 units wide, start with
18-unit DejaVu Sans labels and 2-unit strokes. Italicize variables and keep
indices legible. Use a light background and pair the colors in a
`prefers-color-scheme: dark` rule for viewers that support it.

Clean up spacing and alignment. Leave clearance around labels and arrowheads.
Preserve positions, distances, scale, ordering and crossings whenever they
carry meaning. Never estimate missing data or redraw a plot from guessed values.

Check the rendered figure at reading size against the original and the
surrounding text. Count nodes and edges. Check directions, crossings,
indices, signs and highlighted states. Preserve attribution and license terms.
