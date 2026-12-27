# Set up the agent

![You talk to the architect. The architect hands work to the implementer, and the tester checks the build. All three read the rules file before they start.](../images/tutorial-set-up-the-agent-steps.svg)

<details>
<summary>Text of the diagram, for readers that cannot see it</summary>

Colour key: blue = You; orange = AI agent; green = Written files.

Boxes, nested as drawn:
- **You** (You): talk to one session
- **Architect** (AI agent): writes the specification
- **Implementer** (AI agent): builds
- **Tester** (AI agent): tries to make it fail
- **The rules file** (Written files): each session reads it first

Arrows (from, to, label):
- You --> Architect
- Architect --> Implementer
- Implementer --> Tester
- The rules file --> Architect
- The rules file --> Implementer
- The rules file --> Tester

Arrows: `-->` solid, `..>` dashed.

</details>

Your agent starts each new chat with an empty memory. What you explained yesterday is gone, and the agent fills the gap with a guess. So put your rules in a file that every session reads, and split the work between three sessions.

## The steps

1. **You: keep the project in one folder.** Put it on a service such as GitHub, which records every change and can undo it.
2. **With AI: write the rules file.** Give the agent the [template](templates/CLAUDE.md). It fills in your project, and you correct what is wrong.
3. **You: open three sessions.** The architect talks to you and writes the specification, the files that say what to build. The implementer builds. The tester, or QA (quality assurance), tries to make the build fail.
4. **You: talk only to the architect.** It hands work to the other two and tells you what they found.
5. **With AI: start a word list.** Give each thing one name, so that a new session does not take two names for two things.

> **A prompt for step 2:** Read the rules file. Then tell me in five lines what the project is, what you decide yourself, and what you must ask me.

## The example

![Without a rules file you say on Monday that memory is shown in GB. A new chat on Tuesday shows it in MB, and you correct it again. With the rule in the file, every new session shows GB.](../images/tutorial-set-up-the-agent-example.svg)

<details>
<summary>Text of the diagram, for readers that cannot see it</summary>

Colour key: blue = You; orange = AI agent; green = Written files.

Boxes, nested as drawn:
- **Monday: you say** (You): "Show memory in GB."
- **Tuesday: a new chat** (AI agent): shows memory in MB
- **You say it again** (You): and again next week
- **The rules file** (Written files): Memory is shown in GB.
- **Tuesday: a new chat** (AI agent): reads the file, shows GB
- **Next week: a new chat** (AI agent): reads the file, shows GB

Arrows (from, to, label):
- Monday: you say --> Tuesday: a new chat
- Tuesday: a new chat --> You say it again
- The rules file --> Tuesday: a new chat
- Tuesday: a new chat --> Next week: a new chat

Notes on the diagram:
- With a rules file

Arrows: `-->` solid, `..>` dashed.

</details>

You want a web page that lists your virtual machines with their memory. A virtual machine is a computer that exists only as software.

## Tips

- Add a rule after something went wrong. A long file of rules for every possible case is hard to follow, for you and for the agent.
- Do not leave a rule in the chat's own memory. You cannot see there what the agent kept.

## Your result

A folder with a rules file and a word list, and three sessions that read them.

## Read more

- [Working with the agent](working-with-the-agent.md): the three sessions, their hand-offs, and what each may do.
- [Names and vocabulary](names-and-vocabulary.md): names for files, folders and terms.
