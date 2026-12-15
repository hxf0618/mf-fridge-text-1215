#!/usr/bin/env python3
# Revision: the pickle line stays; worry shared between fridge and
# owner is warmer and funnier than a pure roast.
"""The one line a fridge would text its owner at 3am.

Drafts several candidates, hand-scores each on scene / voice / twist,
and writes the best line under the 160-character cap to /output/entry.txt
(or prints it when /output does not exist, e.g. a local test run).
"""

import os
import sys

MAX_CHARS = 160

# (line, scene, voice, twist) -- scored by hand, 0-10 each.
# scene: recognisable 3am kitchen moment; voice: dry, slightly needy
# appliance; twist: surprise that lands at the end.
CANDIDATES = [
    ("You opened me four times. The cake did not grow back. I checked too.", 8, 8, 9),
    ("It's 3am. The cheese is still cheese. We both need to accept that.", 7, 9, 7),
    ("You stared at me, sighed, and took the pickles. I'm worried about both of us.", 9, 9, 8),
    ("The leftovers from Tuesday have started a union. They want a date.", 7, 8, 9),
    ("I'm humming louder because I'm nervous. Also, your oat milk expires today.", 8, 8, 7),
    ("You said 'just water.' We both saw the whipped cream.", 9, 8, 8),
    ("That yogurt has been here longer than your last relationship. Please let it go.", 7, 9, 8),
    ("I keep the light on for you. The least you could do is close me properly.", 8, 9, 6),
]


def pick():
    eligible = [c for c in CANDIDATES if 1 <= len(c[0]) <= MAX_CHARS and c[0].strip()]
    if not eligible:
        raise ValueError("no candidate fits the character cap")
    return max(eligible, key=lambda c: c[1] + c[2] + c[3])[0]


def main():
    line = pick()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, cap is {MAX_CHARS}"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    else:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
