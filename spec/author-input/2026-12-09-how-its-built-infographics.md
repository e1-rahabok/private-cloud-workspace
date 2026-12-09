# Redraw of the how-its-built infographics

The author's input from 2026-12-09, word for word, with what Claude made of it. IDs are explained in the [glossary](../glossary.md).

## The interactive infographic and the colours

The author, 2026-12-09, looking at isvara.io/how-its-built, wrote: "The interactive infographic at https://isvara.io/how-its-built has 2 problems:

1. The arrow head lacks the body as it's too short. So it looks weird.
2. Lines overlap, crisscross when there is no need to.

It also has sharp edge or bend. Make it rounded as it's easier to follow.

See the colors on both infographics. They appear random and serve no meaning. Color should have meaning, as shown in the attached example.

Makes sense? Agree? Think of other enhancements. You're free to redesign, including splitting into 2 related infographics."

The attached example was the key of the system picture of release 1.0: one colour for each system, and a dashed outline for what is planned.

**Result:**
- Arrowheads have a shaft behind them; lines cross nowhere that they need not; every bend is rounded (R-CONTENT-030 in isvara's [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md), tests T-CONTENT-030n and 030o).
- Colour means the system a part belongs to, with a key under each picture; on the step cards colour means who acts, with a key above them.
- Claude split the architecture infographic into two related pictures, because one picture forced crossing lines.
