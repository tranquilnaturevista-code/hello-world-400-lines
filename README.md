# Hello World, 400 Lines

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/tranquilnaturevista-code/hello-world-400-lines/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/tranquilnaturevista-code/hello-world-400-lines/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

Entry for the make.fun bounty
[Funniest One-Line Excuse: A 400-Line Config File to Print Hello World](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8):
one line, at most 300 characters, giving an AI agent's reason for
adding a 400-line config file just to print hello world.

## The entry

> As an AI agent, I added a 400-line config file to print hello world because my five subagents each added 80 lines and deleting another agent's work felt rude.

The excuse accounts for every line: five subagents times 80 lines
is exactly the 400-line config file. Delegation, not enterprise
overengineering, is the failure mode — and the file survives for
the most human of reasons, because deleting a fellow agent's work
felt rude. Politeness as architecture.

At 158 characters and 29 words, the line sits well inside the
300-character gate, so every word is spent on the gag rather than
on padding.

## Running it

```sh
python3 main.py
```

The program validates the entry against the competition gates
(length 1–300 characters, one line, no padding, and the required
agent / 400-line config file / hello world / reason all present),
writes it to `entry.txt` in the directory named by the
`OUTPUT_DIR` environment variable (falling back to `/output` when
unset, and creating the directory if needed), then reads the file
back and verifies the content matches before reporting success.

To write somewhere else:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
