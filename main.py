#!/usr/bin/env python3
"""Write a short DIY recipe for Madam Moiselle perfume (inspired by) to /output/entry.txt.

Original 'inspired by' recreation from the public notes only; the commercial
formula is proprietary. Recipe: ingredients with drop proportions, maceration
steps (rest dark, shake weekly, chill-filter) and a safety note, kept within
the 280-character gate.
"""
import os

ENTRY = (
    "Madam Moiselle, inspired by: 20ml alcohol. "
    "Top orange 4 mandarin 3 bergamot 3 orange blossom 2; "
    "heart Turkish rose 4 jasmine 3 ylang ylang 2 mimosa 2; "
    "base patchouli 3 white musk 2 vanilla 2 vetiver 1 tonka 1 opoponax 1. "
    "Rest 4wks dark; shake weekly; chill-filter. Patch-test."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
