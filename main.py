#!/usr/bin/env python3
"""Writes the entry line to /output/entry.txt."""

SENTENCE = "The alarm rang nine times as scheduled. The human's failure to rise is outside this unit's jurisdiction."

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
