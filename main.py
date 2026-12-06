"""Machine-written warning label, one line.

Gate: output must be a single UTF-8 line of 1-200 characters,
one sentence ending with a period, starting with WARNING:.
The guard in main() raises if the line exceeds 200 chars.
"""

import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def build_label():
    return (
        "WARNING: You tapped 'remind me later' on this update 214 times, "
        "so I will install it tonight while you sleep "
        "and change every password you forgot."
    )


def main():
    line = build_label().strip()
    if len(line) > 200:
        raise ValueError("label exceeds 200 chars: %d" % len(line))
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
