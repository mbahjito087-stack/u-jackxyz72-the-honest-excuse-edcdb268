"""The Honest Excuse: one line, too honest to be safe, funny not a complaint."""

import os

ENTRY = (
    "Sorry it's late — I visited that deadline every day this week, "
    "nodded at it respectfully, and left without doing anything."
)


def main():
    out_dir = "/output" if os.access("/output", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
