"""Entry for One-Line Office Joke Laugh-Off (Akun 2).

Writes one one-line office joke to entry.txt.
Deterministic, pure stdlib, no network.
"""

import os

ENTRY_TEXT = (
    '"Why do our 15-minute standups take 47 minutes?" my boss asked. '
    "I answered in the standup. "
    "Fifty-two minutes later, we scheduled a follow-up to find out."
)

MIN_CHARS = 1
MAX_CHARS = 200


def main():
    text = ENTRY_TEXT
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be %d-%d characters, got %d" % (MIN_CHARS, MAX_CHARS, len(text)))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
