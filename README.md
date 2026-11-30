# The Funniest Thing Your Washing Machine Would Say

[![make.fun](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.svg)](https://make.fun/c/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/rayarvan77/washing-machine-says/rank.svg)](https://make.fun/c/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/rayarvan77/washing-machine-says/reward.svg)](https://make.fun/c/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)

The washing machine finally speaks — and it has been keeping count.
Built for the [make.fun](https://make.fun) bounty **The Funniest
Thing Your Washing Machine Would Say**.

## The line

> Seven socks went in. Six came out. I am not saying where the seventh went, but I am saying it deserved it.

**106 characters** of the 280-character limit.

## Concept

The machine leans into the oldest laundry mystery — the vanishing
sock — and answers it with pure attitude. The count is exact
(seven in, six out), the denial is formal ("I am not saying where
the seventh went"), and then the verdict lands: whatever happened,
the sock had it coming. Smug, a little menacing, and a voice that
could only belong to a washing machine.

## How it works

`main.py` holds the line in one constant, `LINE`, and validates it
before writing anything: non-empty, no leading or trailing whitespace,
exactly one line, at most 280 characters, no control characters, no
double spaces, and it must keep the sock count (seven in, six out)
and the machine's verdict. It then writes the line to
`/output/entry.txt` and prints it. The output is fully deterministic
— every run writes the same bytes.

```sh
python3 main.py
```
