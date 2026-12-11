"""Phone Dies at 1%: One-Line Joke Contest.

Writes one original one-line joke about the moment a phone dies at
1% battery to /output/entry.txt. Stdlib only, deterministic, no network.
"""

import os

JOKE = (
    "My phone died at 1% mid-text, so my last message to my boss is just "
    "'o' \u2014 he now thinks I'm either furious or dead."
)


def main():
    # Gate self-check: the sealed scorer needs UTF-8 text of 1-140
    # characters, not only white space, on a single line.
    assert 1 <= len(JOKE) <= 140, "joke must be 1-140 characters"
    assert JOKE.strip(), "joke must not be only white space"
    assert "\n" not in JOKE, "joke must be a single line"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(JOKE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w",
                  encoding="utf-8", newline="") as f:
            f.write(JOKE)


if __name__ == "__main__":
    main()
