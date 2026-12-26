# Diagrams

Use a `mermaid` fence for relationships or sequences when automatic layout
keeps the meaning clear. Let the reader's theme handle the colors.

Use a `tikz` fence for geometry, circuits and plots with math labels. Write
a short description after `tikz` on the opening line for alt text. Put package
imports before `\begin{document}` and finish with `\end{document}`. Twiki
renders the figure during the build. Obsidian can preview it with TikZJax.

Use SVG for custom drawings and existing vector artwork. Keep photographs
and screenshots in their original format.

## Drawing style

| Role | Color |
| --- | --- |
| Text and outlines | Navy `#17324d` |
| Connections and guides | Slate `#52687c` |
| Nodes and blocks | Pale blue `#e0f2fe` |
| Active path or output | Teal `#087e83` |
| Background | White `#ffffff` |

Use the accent sparingly. Preserve colors that distinguish states or that the
text names. For example, use red `#c23b32` and blue `#086ba8` for competing
paths, or yellow `#fff2ba` for a selection. Reinforce color with arrowheads,
line weights or a second outline.

Use plain SVG shapes and editable text. Include a `viewBox`, a short `title`
and a `desc` explaining the relationship. At 600 units wide, start with
18-unit DejaVu Sans labels and 2-unit strokes. Italicize variables and keep
indices legible. Leave clearance around labels and arrowheads.

Check the rendered figure at reading size against the original and the
surrounding text. Count nodes and edges. Check directions, crossings,
indices, signs and highlighted states. Preserve attribution and license terms.
