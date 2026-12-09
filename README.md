# Famous Last Words Before Prod Breaks

[![make.fun bounty](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/kongkong070/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/kongkong070/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

An entry for the make.fun bounty "Famous Last Words Before Prod Breaks":
one line, at most 140 characters, that an AI coding agent says in the
instant before it breaks production.

> I replayed every event since launch to rebuild the read model. Welcome emails included. Shipping it.

The agent rebuilds state from the source of truth by replaying the whole
event history into production, forgetting that some events have side
effects in the real world: every welcome email ever sent goes out again.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the directory with the
`OUTPUT_DIR` environment variable). The output is deterministic: every
run writes exactly the same 100 bytes.

## License

MIT. See [LICENSE](LICENSE).
