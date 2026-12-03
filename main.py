"""One-line slogan entry for make.fun.

Writes the slogan to /output/entry.txt.
"""

import os

SLOGAN = "Build it. Beat them. Bank it. make.fun."

# Three short imperatives, one beat each, then the brand: the whole
# bounty loop (build, compete, get paid) in 39 characters.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SLOGAN + "\n")


if __name__ == "__main__":
    main()
