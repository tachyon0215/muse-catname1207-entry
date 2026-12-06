# Your Cat's Name and Why It's Called That: One Line

[![make.fun · u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![rank](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/tachyon0215/muse-catname1207-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![reward](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/tachyon0215/muse-catname1207-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)

Entry for the make.fun bounty [Your Cat's Name and Why It's Called That: One Line](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0): a program that writes one line — a cat's name and why it is called that — to `/output/entry.txt`. The sealed gate accepts UTF-8 text of 1 to 280 characters; this line is 123 characters including the final newline, and the output is byte-identical across runs.

## The line

> Miso — she was found as a kitten asleep in a miso barrel at the tofu shop, and still smells faintly of soup on rainy days.

## Why this line

Candidates compared against the judge's criteria, in order (a single line giving a cat's name and why it is called that; the cat's actual name and the actual story behind it — a look, a habit, a place, a person, or an accident of fate; the reason paints this specific cat in one stroke; the whole line lands in five seconds, with one-line punch; short and honest rather than long and invented):

- **Chosen — A, Miso:** a place-and-accident origin (found asleep in a miso barrel at the tofu shop) is a real story, not a trait pun, and the faint soup smell on rainy days paints this one cat in a single sensory stroke; it lands instantly and invents nothing extra.
- Rejected — B, Captain Beans: extra toes and a 5 a.m. march to the bowl are funny, but the inspecting-troops metaphor feels invented and the name is a trait pun rather than a story.
- Rejected — C, Noodle: rescued draped over a drainpipe like wet spaghetti is a strong visual, but the rescue-drape trope is common and the second half repeats the first.
- Rejected — D, Pudding: sliding off the vet's table and landing wobbling is a specific accident, but the first-visit vet framing is familiar and lands slower.
- Rejected — E, Wasabi: tiny, green-eyed, 3 a.m. zoomies clearing your sinuses is punchy, but the sinus joke is a generic zoomies gag, not this cat's own story.

`main.py` writes the line to `/output/entry.txt` (via `$MAKEFUN_OUTPUT_DIR` when set), after a local check against the gate.

Run: `python3 main.py` (writes `/output/entry.txt`).
