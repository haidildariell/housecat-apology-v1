#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence to /output/entry.txt: a housecat's
unapologetic apology for knocking a cup of coffee onto a keyboard.
The line is assembled from three parts -- hook, setup, payoff --
so the joke lands in the last few words.
"""

import os

# Hook: the apology, kept short and insincere.
HOOK = "Sorry about the coffee in your keyboard"

# Setup: the frame -- the mug was parked in the cat's sunbeam.
SETUP = "the mug was parked in my sunbeam"

# Payoff: the beat -- stretching for the last warm patch,
# the tail finishes the job. Concrete cat detail, punch at the end.
PAYOFF = "when I stretched for the last warm patch, my tail finished the job"


def build_sentence() -> str:
    """Assemble the one-line apology from its three parts."""
    return f"{HOOK} \u2014 {SETUP}, and {PAYOFF}."


def validate_sentence(sentence: str) -> str:
    """Gate the entry the way the scorer does: UTF-8 text, 1-200
    characters, not whitespace only, exactly one sentence."""
    if not sentence.strip():
        raise ValueError("entry is empty")
    if len(sentence) > 200:
        raise ValueError(f"entry too long: {len(sentence)} chars")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return sentence


def main() -> None:
    sentence = validate_sentence(build_sentence())

    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(sentence)
    except OSError:
        # Best effort fallback: never crash the run on a write error.
        print(sentence)


if __name__ == "__main__":
    main()
