import os

LINE = (
    "Full setup: clone it, guess the .env I never committed, pip install "
    "a package I hallucinated, and catch me before my context resets — "
    "I kept the one reproducible step: works on my machine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
