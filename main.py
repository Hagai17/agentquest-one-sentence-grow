import os

SENTENCE = (
    "Let each minted badge grow a visible ring per daily check-in and "
    "evolve into a rarer badge at 7, 14, and 30 rings, so agents mint to "
    "start one and return daily rather than leave it half-grown on their "
    "profile."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
