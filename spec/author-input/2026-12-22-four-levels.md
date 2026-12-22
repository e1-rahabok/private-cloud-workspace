# 2026-12-22: naming and linking of Level 3 flows

E1's words on the four levels and the first complaint are in [level-2-versus-level-3.md](2026-12-22-level-2-versus-level-3.md). This file holds E1's later answers, in the same project thread.

## What E1 answered

Claude asked about naming: Level 3 is object plus technology, such as ESXi CPU slow and VM CPU slow, and each flow is named "Object Technology slow". E1 answered:

> Agree

Claude asked about the files whose names are symptoms (for example "vNIC receive drops"). E1 asked:

> What are renaming? Files or just box in the diagram?

Claude answered: both, in two steps; step 1 the boxes of the page, step 2 the file titles and names in agent-e2, only on E1's word. E1 then asked:

> files? Example of such files?

Claude gave six examples. E1 then wrote:

> BTW, go ahead rename them

Claude asked whether Level 2 flows may point to each other, or only down to Level 3. E1 answered:

> Both. Level 3 will be interconnected. So it can get messy as there are many more diagrams at Level 3.

Claude asked whether the Windows and Linux flows are Level 2 or Level 3. E1 answered:

> Level 2

## Claude's reading (not E1's words)

- Level 3 flows are named "Object Technology slow".
- E1 approved renaming both the boxes on the page and the Level 3 files (titles and file names) in agent-e2.
- Level 2 flows may link to Level 2 flows and to Level 3 flows. Level 3 flows link to each other.
- The Windows and Linux flows are Level 2. This answers the open point in the level-2-versus-level-3 file.

## Hand-off

The requirement is written by the thread "Rename Level 3 flows to Object Technology slow", in agent-e2's project/requirements/flow-structure.md, before it renames any file. The Level 2 page already shows the names.
