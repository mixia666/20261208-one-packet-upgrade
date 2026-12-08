"""Write one vivid sentence, 180 characters at most, naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.

Deterministic: the same line, byte for byte, on every run. No network,
no extra files, no randomness. Python 3.13, standard library only.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 180

LINE = (
    "Toss the flavour sachet, simmer the noodles in a quick pork-bone and "
    "dried-shrimp stock, then crown the bowl with a jammy six-minute egg, "
    "charred scallions and chilli crisp."
)


def build_line():
    """Return the single line, ending with a newline."""
    return LINE + "\n"


def validate_line(text):
    """The gate needs UTF-8 text of 1 to 180 characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")
    if "\n" in text.rstrip("\n"):
        raise ValueError("line must be a single line")
    if text.rstrip("\n") != text.rstrip():
        raise ValueError("line must not have trailing whitespace")


def output_path():
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def main():
    text = build_line()
    validate_line(text)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text, end="")
    print("chars: %d (limit %d)" % (len(text), MAX_CHARS))


if __name__ == "__main__":
    main()
