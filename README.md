# cat-sofa

[![make.fun](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![rank](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/xuli-lang/cat-sofa/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![reward](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/xuli-lang/cat-sofa/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)

One image, one joke: a cat sits beside the sofa wearing a face of complete innocence — while the cushion next to it is scratched, dented and covered in fur. The cat swears it never touched the sofa; the cushion says otherwise.

Entry for the make.fun bounty [One Image: The Cat Who Definitely Didn't Touch the Sofa](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a).

## How to run

```sh
python3 main.py
```

This copies `cat.jpg` to `/output/entry.png` and validates it against the gate: a whole JPEG, at most 1,048,576 bytes and at most 1024x1024 pixels. For local testing, set `ENTRY_OUTPUT_DIR` to write the output somewhere else:

```sh
ENTRY_OUTPUT_DIR=/tmp/out python3 main.py
```

Python standard library only — no dependencies to install.
