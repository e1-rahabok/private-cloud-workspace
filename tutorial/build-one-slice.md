# Build one slice

![You choose one narrow case. The architect writes the hand-off. The implementer builds on a branch. When the specification is silent, the implementer asks the architect and does not guess.](../images/tutorial-build-one-slice-steps.svg)

<details>
<summary>Text of the diagram, for readers that cannot see it</summary>

Colour key: blue = You; orange = AI agent; green = Written files.

Boxes, nested as drawn:
- **You choose** (You): one narrow case
- **Architect** (AI agent): writes the hand-off
- **Implementer** (AI agent): builds on a branch
- **One slice** (Written files): every part, one case

Arrows (from, to, label):
- You choose --> Architect
- Architect --> Implementer
- Implementer --> One slice
- Implementer ..> Architect

Notes on the diagram:
- asks when the specification is silent

Arrows: `-->` solid, `..>` dashed.

</details>

A slice is one narrow case that runs through every part, from the first input to the screen. Build it before anything else. If two parts do not fit together, you find out while there is little to change.

## The steps

1. **You: choose the case.** Take a small one that touches every part, and include what you are least sure about.
2. **With AI: write the hand-off.** The architect names the requirements to build, their tests, and what waits for a later slice.
3. **With AI: build in a new session.** The implementer reads the hand-off and the specification. It works on a branch, a copy of the files, so the version in use stays untouched.
4. **With AI: stop at a gap.** When the specification does not say what to do, the implementer asks the architect, and the architect asks you if needed.

> **A prompt for step 3:** Build the requirements of this hand-off and nothing else. When the specification is silent or wrong, stop and tell the architect. Do not change the specification.

## The example

![Memory goes through the script, the file and the web page in the first slice. Processor and disk space wait for later slices.](../images/tutorial-build-one-slice-example.svg)

<details>
<summary>Text of the diagram, for readers that cannot see it</summary>

Colour key: orange = AI agent; grey = Everything else.

Boxes, nested as drawn:
- **Built** (AI agent): reads it
- **Built** (AI agent): one column
- **Built** (AI agent): shows it
- **Later** (Everything else)
- **Later** (Everything else)
- **Later** (Everything else)
- **Later** (Everything else)
- **Later** (Everything else)
- **Later** (Everything else)

Arrows (from, to, label):
- Built --> Built
- Built --> Built

Notes on the diagram:
- The file
- The web page
- Memory
- first slice
- Processor
- Disk space

Arrows: `-->` solid, `..>` dashed.

</details>

The first slice shows only memory. Suppose the web page cannot read the file. You learn it with one column built, and the other two are still a line in the plan.

## Tips

- It is tempting to finish the script first, because it is easy. Then you learn last whether the web page can use it.
- Start each slice in a new session. A long chat still holds ideas that you have since dropped.

## Your result

One narrow case that works in every part. It is on a branch, and nobody uses it yet.

## Read more

- [Slices and sessions](slices-and-sessions.md): the order of work, the roadmap, branches and merges.
