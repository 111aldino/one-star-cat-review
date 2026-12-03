# One-star review of a work-from-home setup, written by the cat.
import os

TEXT = (
    "One star. He stole my chair, bans naps on my warm keyboard, "
    "talks to screen humans, lunch late. Feed me or I unplug it all."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
