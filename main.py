"""Entry for make.fun bounty: Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (at most 199 characters) to /output/entry.txt:
the expired-session notice, rewritten so the loss feels complete.
"""

import os

LINE = (
    "For your security, this session ended 4 minutes ago. We watched you "
    "keep typing so the loss would feel complete."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
