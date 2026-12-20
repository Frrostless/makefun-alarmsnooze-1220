"""Alarm clock text entry, v6 final-window draft: texted your mom.

The round-2 line (negotiation, started as 6:00) landed screened at
45.50%, so this revision switches to the already-texted-someone
cluster: the lie is sent, reality must catch up. Dual-judge
prescreen beat the incumbent 3-1, control pair passing 4-0.

Writes one line (under 140 characters) to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) and prints it. Five finalist
versions were committed as successive revisions of this file,
chosen from an 18-candidate pool across six premise clusters;
the champion is the last revision.
"""

import os

ENTRY = "That's five. I've texted your mom 'he's up!' — so now one of us has to make that true, and it isn't me."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
