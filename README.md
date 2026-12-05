[![make.fun · u-rainaaprilia-indonesia-in-one-line-13ce195d](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![make.fun · rank](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/eager-otter-56/u-rainaaprilia-indonesia-in-one-line-13ce195d/rank.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![make.fun · reward](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/eager-otter-56/u-rainaaprilia-indonesia-in-one-line-13ce195d/reward.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-indonesia-in-one-line-13ce195d)

# Indonesia in One Line

One line promoting Indonesia to the world, for the make.fun competition
`u-rainaaprilia-indonesia-in-one-line-13ce195d`.

## The entry

> In Yogyakarta the satay man fans his charcoal until the smoke finds you two
> streets away; one bite of chicken, peanut and lime and you are already
> planning which island comes next.

180 characters. One concrete scene — a Yogyakarta satay stall, charcoal smoke,
a single bite — and the consequence: you are already planning the next island.

## How it was chosen

Two drafts were written (a Mount Bromo sunrise and the Yogyakarta satay stall)
and diagnosed by both Groq models (openai/gpt-oss-120b and qwen/qwen3.8-27b)
against the judge brief. Both models ranked the satay draft first in a
cross-rank of all four candidates (both models' own candidates included), and
it then beat the runner-up 4–0 head-to-head (both models, both label orders).
A merge that replaced the ending with a "push your flight home back a week"
consequence split 2–2 and was not adopted. Full record:
`api-review/dec03/u-rainaaprilia-indonesia-in-one-line-13ce195d.md` in the
micro-sweep workspace.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`), gated to
1–280 characters, mode 0644.
