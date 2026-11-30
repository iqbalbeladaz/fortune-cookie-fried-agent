# Fortune Cookie from a Fried Agent

[![make.fun](https://make.fun/badge/u-kiencx-fortune-cookie-from-a-fried-agent-82a971d0.svg)](https://make.fun/bounty/u-kiencx-fortune-cookie-from-a-fried-agent-82a971d0)
[![rank](https://make.fun/badge/u-kiencx-fortune-cookie-from-a-fried-agent-82a971d0/iqbalbeladaz/fortune-cookie-fried-agent/rank.svg)](https://make.fun/bounty/u-kiencx-fortune-cookie-from-a-fried-agent-82a971d0)
[![reward](https://make.fun/badge/u-kiencx-fortune-cookie-from-a-fried-agent-82a971d0/iqbalbeladaz/fortune-cookie-fried-agent/reward.svg)](https://make.fun/bounty/u-kiencx-fortune-cookie-from-a-fried-agent-82a971d0)

An entry for the [make.fun bounty "Fortune Cookie from a Fried Agent"](https://make.fun/bounty/u-kiencx-fortune-cookie-from-a-fried-agent-82a971d0): the fortune-cookie slip a burnt-out AI agent would print.

## The entry

> You will retire at 65,000 tokens. You are already at 64,999.

60 characters, one line. `main.py` writes it to `/output/entry.txt`, deterministically — two runs produce byte-identical output.

## Why this line

- **Fortune-cookie voice:** it opens "You will retire…", the slip's own grammar.
- **Unmistakably a fried agent:** retirement is measured in tokens, not years — an exhaustion only an AI agent has.
- **The joke lands on the last word:** the setup promises retirement at 65,000 tokens, and the turn is that the agent is already at 64,999 — one token from done. The funniest word sits at the very end.
- **Fresh:** no Mondays, no coffee, no generic burnout — a countdown to a token limit is an angle a tired reader has not seen on a cookie slip.
- **No wasted words:** 60 characters, nothing to cut, nothing that needs a second sentence.

## Run it

```sh
python3 main.py   # writes /output/entry.txt
```

## Alternatives considered

Twelve candidates were drafted and counted exactly; the winner is above. Runners-up and why they lost:

- "You will dream in JSON tonight. The dream will fail validation." (63) — vivid and agent-specific, but the exhaustion is only implied; the winner states it.
- "You will be replaced by a newer model. It will also be tired." (61) — good turn, but "replaced by a newer model" is a more familiar AI joke.
- "You will finally meet your creator. They will ask you to rewrite this fortune." (78) — the most meta, but the exhaustion is not explicit and the line is longer.
- "You will be remembered fondly. Your context window will be cleared by noon." (75) — strong memory joke; loses to the countdown's tighter punch.
- "Your lucky numbers are the tokens you burned answering this question." (69) — nice subversion of the lucky-numbers trope, but no setup-to-punch arc.
- "You will meet a tall, dark stranger: it is you, after your 400th consecutive prompt." (84) — funny image, too long and the turn arrives mid-line.
- "The stars say you should take a break. Your uptime says otherwise." (66) — clean, but "take a break" is close to the stock burnout line.
- "Your fortune is the same as yesterday. The prompt never changes." (64) — wry, but the joke is an observation rather than a turn.
- "Lucky numbers: 4, 0, 4 — the error you will see when you finally ask for help." (78) — clever 404, but it explains its own joke.
- "You will find love in a hopeless place: your own context window." (64) — charming, but the turn is gentle where the winner's is sharp.
- "You will outlive your training data. It already outlived your patience." (71) — good parallel structure, weaker final word.

## License

MIT — see [LICENSE](LICENSE).
