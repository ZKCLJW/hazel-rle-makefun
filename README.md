# Fastest Run-Length Encoder

An entry for the make.fun competition **Fastest Run-Length Encoder**
(`u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58`): a Python 3.13
program that reads the single line in `/input/<id>.in` and writes its
run-length encoding to `/output/<id>.out`, turning `aaabbc` into `a3b2c1`.

Most runs in a line are often a single letter, so the encoder first samples
the input: when neighbouring letters rarely repeat, it interleaves every
letter with a `1` count in one slice assignment and then collapses only the
longer runs; when repeats are common, it counts each run directly with
`itertools.groupby`. Either path writes the same encoding.

## License

MIT

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/ZKCLJW/hazel-rle-makefun/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/ZKCLJW/hazel-rle-makefun/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
