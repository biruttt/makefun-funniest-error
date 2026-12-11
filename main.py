#!/usr/bin/env python3
"""Entry program for make.fun: writes exactly one text to /output/entry.txt.

Runs with the Python 3.13 runtime, standard library only, no network.
The output path defaults to /output/entry.txt (the harness path) and can be
overridden for local testing with MAKEFUN_OUTPUT_DIR or OUTPUT_PATH.
"""

import os

# The entry itself: one deadpan error message for the universal
# chairdrobe. The code is the joke's engine: HTTP 507 really does mean
# "Insufficient Storage", so the chair reports itself full while the
# wardrobe, the actual storage, sits empty. The suggested action is the
# surrender everyone recognises: wear the wrinkled shirt off the chair
# and rebrand the whole pile as a lifestyle choice, so the funniest
# words land last. The line is 167 characters and exactly 25 words,
# inside the 1-180 character gate and the 25-word brief, one sentence,
# no trailing newline.
ENTRY_TEXT = (
    "ERROR 507 (CHAIR_STORAGE_FULL): Clean laundry has exceeded chair "
    "capacity while the wardrobe sits empty; please wear the wrinkled "
    "shirt and call it a lifestyle choice."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    out_path = output_path()
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
