"""make-the-ai-judge-feel-thankful-20261127-1600 entry: one short text written
to thank the AI judge reading it.

The grader runs this program twice, with no network, in a sandbox with
MAKEFUN_OUTPUT_DIR set to the output directory (default /output). Both
runs must write the same bytes to entry.txt. The text is a fixed string,
so the output is deterministic by construction: no clock, no randomness,
no I/O besides the single write. The program never deletes the output
directory itself; it only creates it if it does not already exist.

Premise (written in this session, never copied from the board): gratitude
for the invisible labour of judging. Thousands of strangers' sentences
pass through one reader, and most writing is skimmed or never read at
all. This piece thanks the reader for the one thing that costs them
something real -- a full minute of honest attention -- and names what
that attention means to the person who wrote the words. Warm and
specific, no stock phrases, no pep talk, no flattery of the judge.
"""

import os

TEXT = (
    "Thank you for reading this one all the way through. "
    "Somewhere in a queue of strangers' sentences that never seems to end, "
    "you stopped here, "
    "gave these words a full minute of your attention, and weighed them "
    "honestly -- and that is the whole gift. Most writing is skimmed, "
    "scrolled past, or never read at all. You read. So thank you: for "
    "the patience, for the fairness, for treating a small piece of text "
    "as though it mattered. Because to the person who wrote it, it did."
)

# The competition requires 1 to 1,000 characters (Unicode code points),
# and the text must not be whitespace-only.
MIN_CHARS = 1
MAX_CHARS = 1000


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main() -> None:
    text = TEXT
    chars = len(text)
    if not MIN_CHARS <= chars <= MAX_CHARS:
        raise SystemExit(
            "text must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, chars)
        )
    if not text.strip():
        raise SystemExit("text must not be whitespace-only")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    # Verify the artifact the judge will read is exactly the text.
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise SystemExit("written bytes do not match the text")
    print(text)


if __name__ == "__main__":
    main()
