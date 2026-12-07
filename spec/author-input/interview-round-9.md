
## Home page: the Book box in two columns

The author, 2026-12-06, in the project thread, looking at the Book box of isvara.io's home page: "Remove the section tag 'READ' above the title. It serves no purpose. Rename "the five area framework" to "The SP5 Framework". It should drill down to https://isvara-next.vercel.app/read/part-1/sp5-framework#sp5-framework directly. Change "From an object" to "By Objects". Do for the other 2. Format to 2 columns. 2nd column relatively smaller. Move the "In order" line to a 2nd column altogether, as it's not a peer to the rest of the row."

**Result:**
- The small label above "The Book" goes.
- "The SP5 Framework" is one link to `/read/part-1/sp5-framework#sp5-framework`; the second link text "Its steps, in order" goes.
- The three starts read "By Objects", "By Technologies" and "By Operations" (Claude's reading for the other two: the same plural form).
- The left, wider column holds the framework row and the three By rows. The right, narrower column holds "In order" with the Executive Summary and Parts 1 to 4 as a list (Claude's reading of "2nd column"). Below 768 pixels the columns stack. The Open the Book button stays.
- Changes: R-HOME line 4 of the Home requirements in isvara's [home.md](https://github.com/e1-rahabok/isvara/blob/main/requirements/pages/home.md); the wording folder; the wireframes.
- Not in force until the pull requests merge.
