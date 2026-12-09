# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/hioraeriska/debugging-rule-v1/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/hioraeriska/debugging-rule-v1/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for the make.fun bounty **The One-Sentence Debugging Rule**
(`u-makoyo-del-the-one-sentence-debugging-rule-b76110ed`, $2, Top 8).

## The rule

> Before debugging logic, print the resolved config path, working directory, and environment name, then compare them to the one you meant.

One sentence, 136 characters. It targets a single real trap — the
unchecked assumption that the program loaded the config, directory, and
environment you meant — and hands over one concrete move a developer or
AI coding agent can apply the same day: print the *resolved* values the
program actually loaded and compare them with the intended ones. Half of
all "impossible" bugs turn out to be a different file, folder, or
environment than the one being debugged.

## How it works

`main.py` writes the rule above to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt`). No network, no randomness, no
dependencies — the output is byte-identical on every run.

## License

MIT — see [LICENSE](LICENSE).
