# The order of your checks

![The mechanic's checks in order: measure the fuel use, ask about the trips and the season, check the tyres and brakes, then the engine. Each check can end the search.](images/06-order-of-checks.svg)

<details>
<summary>Text of the diagram, for readers that cannot see it</summary>


Boxes, nested as drawn:
- **1  Measure**: how much more fuel?
- **2  Ask**: shorter trips? colder weather?
- **3  Look**: soft tyre? a brake that drags?
- **4  Read**: engine fault codes
- **The search ends at the first check that explains the problem**

Arrows (from, to, label):
- 1  Measure --> 2  Ask
- 2  Ask --> 3  Look
- 3  Look --> 4  Read
- 1  Measure ..> The search ends at the first check that explains the problem
- 2  Ask ..> The search ends at the first check that explains the problem
- 3  Look ..> The search ends at the first check that explains the problem
- 4  Read ..> The search ends at the first check that explains the problem

Arrows: `-->` solid, `..>` dashed.

</details>

Somebody brings you a problem. What do you check first, and why that?

Most people start with a suspect, and it's usually the last thing that changed. That's a guess. You work in a better order, often without noticing it. You find out how big the problem is, and then you try the causes in a sequence that saves time. A less experienced person can follow that sequence once you write it down.

## The steps

1. Take one question from your topic. Write your checks as a numbered list, in the order you really do them.
2. Put the measurement first. How big is the problem, since when, and compared with what?
3. After each check, write every result it can give, and where each one leads. The reader must never have to guess the next step.
4. Give the reason for the order. A check comes early because it's cheap, because it's often the cause, or because it's dangerous to miss.
5. Write what to do when every check comes back clean. The cause can be something that you didn't think of.
6. Hand the list to a less experienced person and watch them use it. Say nothing. Each question they ask you is a line that's missing.

## The example

1. Measure. Fill the tank twice, and divide the litres by the distance. If the use hasn't gone up, stop here.
2. Ask about the trips and the season. If the trips got shorter or the weather got cold, you have a likely cause. Measure again when that changes.
3. Check the tyres and the brakes. If a tyre is soft, fill it. If one wheel is much hotter than the others after a drive, its brake drags.
4. Read the fault codes of the engine. If there are none, go to step 5.
5. Write down what you ruled out, and pass the car to a specialist.

The first two checks need no tools. That's why they come first.

## A lesson from Agent E2

The troubleshooting lists in Agent E2 [measure the problem before they look for its cause](https://github.com/e1-rahabok/agent-e2/blob/main/project/knowledge-rules/flow-standard.md). A recent change counts as a possible cause, and it's read after the measurements.

## Tips

- Write what you do. What the manual says you should do is often a different list.
- When one check needs ten checks of its own, give it its own list.

## Your result

You have a list of checks that a less experienced person can follow without you.
