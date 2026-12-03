"""Entry for One-Line Office Joke Laugh-Off (Akun 2) — reviser rewrite.

Rewritten from scratch with a different structure (composed of small
classes: a joke source, a gate validator and an entry writer). The entry
text itself is unchanged. Deterministic, pure stdlib, no network.
"""

import os
import sys


class JokeSource:
    """Holds the single office joke, assembled from its beats."""

    BEATS = (
        '"Why do our 15-minute standups take 47 minutes?" my boss asked.',
        "I answered in the standup.",
        "Fifty-two minutes later, we scheduled a follow-up to find out.",
    )

    def text(self):
        return " ".join(self.BEATS)


class GateValidator:
    """Enforces the competition gate: 1-200 UTF-8 chars, one line."""

    def __init__(self, minimum=1, maximum=200):
        self.minimum = minimum
        self.maximum = maximum

    def check(self, text):
        if not isinstance(text, str):
            raise ValueError("entry must be a string")
        size = len(text)
        if size < self.minimum or size > self.maximum:
            raise ValueError(
                "entry must be %d-%d characters, got %d"
                % (self.minimum, self.maximum, size)
            )
        if "\n" in text or "\r" in text:
            raise ValueError("entry must be exactly one line")
        if not text.strip():
            raise ValueError("entry must not be only whitespace")
        text.encode("utf-8")
        return text


class EntryWriter:
    """Writes the validated entry to entry.txt in the output dir."""

    FILENAME = "entry.txt"

    def __init__(self, output_dir):
        self.output_dir = output_dir

    def write(self, text):
        os.makedirs(self.output_dir, exist_ok=True)
        path = os.path.join(self.output_dir, self.FILENAME)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(path, 0o644)
        return path


class EntryPipeline:
    """Runs source -> gate -> writer."""

    def __init__(self):
        self.source = JokeSource()
        self.validator = GateValidator()
        self.writer = EntryWriter(
            os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        )

    def run(self):
        text = self.validator.check(self.source.text())
        return self.writer.write(text)


def main(argv=None):
    del argv
    EntryPipeline().run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
