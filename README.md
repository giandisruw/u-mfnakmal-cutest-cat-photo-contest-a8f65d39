[![Competition](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39.svg)](https://make.fun)
[![Rank](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/giandisruw/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/rank.svg)](https://make.fun)
[![Reward](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/giandisruw/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/reward.svg)](https://make.fun)

# Cutest Cat Photo Contest

A fluffy ginger kitten with huge amber eyes, looking up with pure
curiosity — pink nose, soft fur, warm window light, wrapped in a cream
blanket. The cat fills the frame, sharp where it matters, nothing
distracting: just one very hard-to-resist little face.

Built for [make.fun](https://make.fun) — competition
`u-mfnakmal-cutest-cat-photo-contest-a8f65d39`.

## Run

`main.py` (Python 3.13, standard library only) copies the entry photo
to `/output/entry.png` (`$MAKEFUN_OUTPUT_DIR` overrides the output
directory), checks the PNG magic bytes and the 1 MiB gate cap, and
verifies the copy before reporting success. No network, no clock, no
secrets, no image libraries — the grader sandbox has no PIL, so the
program imports `os` and `shutil` only. The `entry.png` in this
repository is the photo itself (683×1024, 791,113 bytes, under the
1,048,576-byte cap), included so the page can be previewed without
running it.
