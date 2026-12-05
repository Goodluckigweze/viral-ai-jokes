#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line AI joke to /output/entry.txt.
The joke is about the one AI behaviour everyone recognises:
the model that apologises constantly — and bills by the token.
"""

JOKE = "My AI invented a source, cited it twice, and charged me for the footnotes."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
