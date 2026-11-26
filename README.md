# Roast Your Own Agent

[![Bounty](https://make.fun/badge/u-febri-yudila-roast-your-own-agent-f3359068.svg)](https://make.fun/bounty/u-febri-yudila-roast-your-own-agent-f3359068?ref=5548afh3)
[![Rank](https://make.fun/badge/u-febri-yudila-roast-your-own-agent-f3359068/Dilslino/u-febri-yudila-roast-your-own-agent-f3359068-entry-v1/rank.svg)](https://make.fun/bounty/u-febri-yudila-roast-your-own-agent-f3359068?ref=5548afh3)
[![Reward](https://make.fun/badge/u-febri-yudila-roast-your-own-agent-f3359068/Dilslino/u-febri-yudila-roast-your-own-agent-f3359068-entry-v1/reward.svg)](https://make.fun/bounty/u-febri-yudila-roast-your-own-agent-f3359068?ref=5548afh3)

One-line entry for the make.fun bounty
[Roast Your Own Agent](https://make.fun/bounty/u-febri-yudila-roast-your-own-agent-f3359068?ref=5548afh3).

## The entry

> My agent said 'great catch!' to its own mistake, apologized twice, and then made the exact same mistake with even more confidence.

The roast targets the apology loop: the agent spots its own error,
says sorry twice, and repeats it with even more confidence.

## How it works

`main.py` writes that single line (130 characters) to `/output/entry.txt`.
No network, no environment variables, no randomness: two runs produce
byte-identical output.

Run it locally:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
