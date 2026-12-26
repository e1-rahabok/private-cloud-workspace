# A form that AI can digest

![One long document becomes several small files. Each file has one topic, each line has one fact, and links join the files that belong together.](images/07-form.svg)

<details>
<summary>Text of the diagram, for readers that cannot see it</summary>


Boxes, nested as drawn:
- **Short trips**: its own file
- **Fuel use of a car**: one topic, one fact on each line, one word for each idea
- **A long document**: everything in one place
- **Tyre pressure**: its own file

Arrows (from, to, label):
- A long document --> Fuel use of a car
- Fuel use of a car --> Short trips
- Fuel use of a car --> Tyre pressure

Notes on the diagram:
- links

Arrows: `-->` solid, `..>` dashed.

</details>

Does the form matter, if AI can read anything?

It does. For each question, AI usually gets a few passages that seem to match, and it answers from those. It doesn't sit down with your whole library. So a passage has to make sense when it's read alone. "As I said above, this makes it worse" is clear in your article, and it means nothing by itself.

## The steps

1. Give each topic one file. Use a title with the words that people ask with.
2. Write one fact on each line. When a line is wrong, you can correct it and leave the rest alone.
3. Name the thing in every line. Replace "it" and "this" with the name.
4. Choose one word for each idea and use it everywhere. List the other words once, as "also called".
5. Give each fact one home. When another file needs it, link to the home.
6. Keep the same order in every file: what it is, how it works, the wrong beliefs, the checks, the sources. End with a status, draft or reviewed.

AI can do most of this rewriting from your list of claims. The next page is about checking what it wrote.

## The example

> **Fuel use of a car**
>
> - Also called: fuel consumption, mileage.
> - Fuel use is the number of litres that a car burns over 100 kilometres.
> - A short trip raises fuel use, because a cold engine burns more fuel. The effect is larger in winter. See the file Short trips.
> - A tyre below the pressure on the door label raises fuel use. See the file Tyre pressure.
> - Wrong belief: "The dashboard shows my exact fuel use." The car calculates the number. Measure fuel use at the pump.
> - First check: measure fuel use over two full tanks.
> - Source: the mechanic's own cases. Status: draft.

## A lesson from Agent E2

Agent E2 holds more than 300 files, and [each fact has one home](https://github.com/e1-rahabok/agent-e2/blob/main/KNOWLEDGE-ENGINEERING.md#2-where-the-knowledge-lives). When many files need the same fact, they link to it. A copy goes out of date without anyone noticing. This is [what one file looks like](https://github.com/e1-rahabok/agent-e2/blob/main/ai-knowledge/vsphere/technology/cpu/metrics/virtual-motherboard/ready.md).

## Tips

- Read one line aloud to a person who hasn't seen the rest. If they ask "what does?", name the thing.
- Keep the reasons. A list of bare facts loses the part that only you could write.

## Your result

You have a small set of files that both a person and AI can read.
