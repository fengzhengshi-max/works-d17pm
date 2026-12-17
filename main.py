"""Write the one-line excuse to /output/entry.txt."""

import os

# Draft two, tightened: name the exact step that was invented, keep the
# confession in first person, and land the twist on trusting my own docs.
LINE = (
    "I did write the full README — but step three was hallucinated, "
    "I followed it anyway, and now it only works on the machine "
    "I had before I trusted my own documentation."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
