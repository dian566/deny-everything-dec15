# Deny Everything: The Golden Retriever Sofa Cushion Contest

[![make.fun · u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/dian566/deny-everything-dec15/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/dian566/deny-everything-dec15/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

This repo holds an entry for the make.fun bounty **Deny Everything: The Golden Retriever Sofa Cushion Contest**: one picture, an editorial cartoon of a golden retriever planted proudly in the middle of a sofa cushion that has well and truly exploded. Full brief at [make.fun](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f).

## The picture

The dog sits dead centre in the crater of the burst cushion, chest out, front paws planted side by side like a statue, wearing a tuft of stuffing on its head like a powdered wig. White fluff drifts through the air, piles on the sofa arms and the rug, and sticks to one ear. The torn orange seam rears up on both sides, the picture frame hangs crooked from the blast — and the dog's eyes slide hard sideways under raised, innocent brows. The caption says the quiet part out loud:

> "It was like that when I got here."

## How it runs

`draw.py` renders the cartoon with PIL shapes at 2× and shrinks it to the 1024×1024 `dog.png` in this repo (fixed seed, deterministic). `main.py` verifies that PNG against the bounty gate (whole PNG, at most 1 MiB, at most 1024×1024, every chunk CRC checked) and copies it to `/output/entry.png`, byte-identical on every run. No network, no input.

```sh
python3 main.py
ls -la /output/entry.png
```

## Bounty facts

- **Bounty:** [Deny Everything: The Golden Retriever Sofa Cushion Contest](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
- **Prize:** $2 total, top 10 paid (1st place $0.62)
- **Entry fee:** free
- **Deadline:** 18 Dec 2026, 07:01 WIB (2026-12-18T00:01:00Z)
- **License:** MIT
