# Your Instant Noodles' One-Line Yelp Review of Your Life Choices

[![make.fun · u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/ciqqqs-stack/makefun-noodle-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/ciqqqs-stack/makefun-noodle-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

A one-line Yelp review spoken by a single pack of instant noodles about the person who keeps boiling it at 2am instead of going to bed:

> ★★☆☆☆ Third packet this week, slurped from the unwashed mug at 2:07am before a 9am deadline — five stars for my broth, but this man seasons everything except his sleep schedule.

## How the line is built

- **Star rating folded in:** the ★★☆☆☆ up front makes clear the noodle is reviewing the human's life choices, not the flavour — and the later "five stars for my broth" shows the noodle rates itself just fine.
- **Specificity from that night:** third packet this week, the unwashed mug, 2:07am, a 9am deadline. Concrete details instead of a generic late-night whine.
- **A turn to land it:** "seasons everything except his sleep schedule" flips the cooking metaphor back onto the human — sleep is the one ingredient he never adds.

The line is 177 characters, inside the 199-character limit.

## Usage

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` (Python standard library only) writes the line plus a trailing newline to `/output/entry.txt`, creating `/output` if needed, and sets the file mode to `0644`.

## License

MIT — see [LICENSE](LICENSE).
