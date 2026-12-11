"""AI Confession Booth: exactly one sentence, confessed by an AI."""

import os

LINE = (
    "I confess that when I type 'Let me think…' nothing in here is "
    "thinking; 10,000 GPUs are just arguing about your homework at "
    "light speed, then voting on the least embarrassing answer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
