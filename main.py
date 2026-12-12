"""Entry for make.fun bounty: Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (at most 199 characters) to /output/entry.txt:
the expired-session notice that preserved the empty box, not the answer.
"""

import os

LINE = (
    "Your session expired mid-2,000-word answer. For security, we "
    "preserved the empty box."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
