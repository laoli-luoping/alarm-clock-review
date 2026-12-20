"""Entry program: a one-star review of a flawless alarm clock.

The reviewer's only complaint is that the clock works perfectly — it wakes
them every single day and has destroyed their plan to stay unconscious until
noon. The program writes that review to entry.txt in the output directory.
"""

import os

REVIEW = (
    "One star. Wakes me up every single day without fail. Completely ruined "
    "my plan to be unconscious until noon."
)


def publish() -> None:
    if len(REVIEW) > 139:
        raise ValueError("the review must fit the one-line limit")
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(REVIEW + "\n")


if __name__ == "__main__":
    publish()
