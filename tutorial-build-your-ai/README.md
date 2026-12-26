# Build Your AI: the guide

The pages that guide a human expert, in any field, from what they know to files that AI can digest and that other people can use. isvara.io shows them at `/build-your-ai`. The rules for a page are R-CONTENT-034 in isvara's [content.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/content.md).

- Pages: the numbered files of this folder, in order. Each has the sections The steps, The example, A lesson from Agent E2, Tips and Your result. A step opens with who does it, "You" or "With AI", and the site shows it as a card.
- Example: one car mechanic and the fuel use of a car, on every page. The mechanic is invented. The facts about cars are from [fueleconomy.gov](https://www.fueleconomy.gov/feg/maintain.jsp), the site of the United States government on fuel use.
- Voice: Voice A of [voices.md](../writing/voices.md), with the reader test before a merge.
- Pictures: two for each page in [images/](images), `NN-steps` and `NN-example`, each with a narrow drawing for a phone. `images/draw.py` draws them: run `python3 draw.py` from that folder, and never edit an SVG by hand.
- Colours: blue is what the reader does, orange is AI at work, green is what the reader writes down, and other people and things are grey. A box in `draw.py` takes one of these roles, and the key under each picture comes from the roles it uses.
