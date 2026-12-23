import os

# One short unsent text in a natural typed voice, written exactly as-is on every run.
SENTENCE = "hey mom, your name lit up at dinner and i let it ring cause i figured i'd call you back in the morning"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
