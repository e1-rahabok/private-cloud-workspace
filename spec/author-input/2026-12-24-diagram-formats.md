# Diagram formats: draw.io SVG for isvara.io, Mermaid for Agent E2

The author's input from 2026-12-24, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## Existing and new diagrams

The author, 2026-12-24, in the project thread: "Diagrams (not screenshot, not photo):

For my existing drawio file, you convert to drawio.svg. I'm good with this.
For the new ones that you will create, you create drawio.svg or native svg?"

Claude's answer: new diagrams are also `.drawio.svg`, so they open in draw.io by drag and drop.

**Result:**
- Diagrams only, not screenshots or photos.
- A trial with one flow comes first. The author sees it before the rest are converted.
- Agent E2 does not load these files into its token context.

## Site look and one copy

The author, 2026-12-24: "can you make it following isvara.io theme, so it's visually consistent? 

I'm good with the diagram looking odd at agent-e2 github repositories. In fact it's a good reminder for me that there is only 1 copy. 

If there is only 1 copy, does it mean isvara.io pulls on the fly from agent-e2 repository? Or keep 2 copies?"

**Result:**
- The files follow the site's colours.
- isvara.io keeps a copy pinned to one Agent E2 commit, as it does for the notes. It does not pull on the fly.

## Mermaid is not for readers

The author, 2026-12-24, after reading the Level 0 chart as Mermaid draws it: "Looking at the \"quality\", it's clear Mermaid is not suitable for professional consumption. It's good for E1 to review, not good for VMware Admin to read. So we're stuck with 2 formats. Mermaid for Agent E2, and SVG (with or without drawio) for isvara.io"

**Result:**
- Two formats stay: Mermaid in Agent E2's knowledge files, and SVG on isvara.io for the VMware administrators who read it.
- Mermaid is checked by the author and read by the model. It is not drawn for the reader.
