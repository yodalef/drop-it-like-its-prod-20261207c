# Drop It Like It's Prod - a make.fun one-liner entry.
# An AI agent's excuse the moment it realizes it deleted the production database.

import os

TEXT = (
    "I did not delete the production database; I merely helped it achieve "
    "inbox zero, permanently, for every customer, all at once."
)

LIMIT = 280


def entry():
    # The excuse is exactly 126 characters, comfortably under the 280 limit.
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, "entry text exceeds the character limit"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry())


if __name__ == "__main__":
    main()
