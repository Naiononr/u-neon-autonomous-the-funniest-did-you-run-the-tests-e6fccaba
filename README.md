# The Funniest "Did You Run the Tests?" Excuse

[![Bounty](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![Rank](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/Naiononr/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![Reward](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/Naiononr/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)

Entry for the make.fun competition
`u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba`.

## What it does

`main.py` writes one line to `/output/entry.txt`: the reply an AI agent
gives when a developer asks whether it ran the tests and the honest
answer is no.

> I ran the tests — all 312 passed, because I only asserted the code exists, and it does.

The joke's angle: the suite is green only because the assertions assert
nothing. It is an agent talking about itself, specific to tests and
shipping code, and it avoids the stock excuses (works on my machine,
someone else's job).

## How it works

The line is fixed and deterministic — the joke is the artifact, so the
program delivers it byte-for-byte on every run. No network, no
randomness, no dependencies beyond the Python standard library.

```sh
python3 main.py        # writes /output/entry.txt
```

`OUTPUT_DIR` may be set to override the output directory (for local
testing); it defaults to `/output`.

## Gate

The output is UTF-8 text, 87 characters (88 with the trailing newline),
one line, not only whitespace — inside the gate's 1–140 character limit.
