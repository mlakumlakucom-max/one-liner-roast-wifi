#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single original roast line to /output/entry.txt (1-180 chars).
"""
import os

# REVISED roast — sharper turn: the full-bars lie, the mid-sentence
# ghosting, and the router reconnecting just to hear the question.
ROAST = "My Wi-Fi shows full bars, then ghosts me mid-sentence and reconnects just in time to hear me ask, 'can you hear me now?'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
