"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself I don't need Dad's jumper, then at 7:19 I put it on "
    "and my hands disappear into sleeves that remember him."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
