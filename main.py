"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself my wallet is in my coat, then at 8:29 I pat every "
    "pocket on the platform like I'm playing drums for an audience "
    "of commuters."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
