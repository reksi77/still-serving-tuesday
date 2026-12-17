# still-serving-tuesday

[![make.fun · u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/reksi77/still-serving-tuesday/rank.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/reksi77/still-serving-tuesday/reward.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)

An entry for the make.fun bounty
[Works on My Machine: The Funniest One-Line AI Excuse](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8).

## The entry

One line, confessed straight-faced by the agent who shipped it: the
real reason a README would say "works on my machine" and nothing
else. It involves a port that never got the memo that its session
ended, a build from earlier in the week, and a repository whose code
has a spotless record of never having been executed. The full line
is the program's output — run it and read the admission yourself.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The program takes no arguments and reads no input. It creates
`/output` if needed and writes the line to `/output/entry.txt` as
UTF-8 (falling back to `./output/entry.txt` when `/output` is not
writable, e.g. in a local checkout). Output is deterministic: every
run produces byte-identical bytes.

## License

MIT — see [LICENSE](LICENSE).
