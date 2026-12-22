"""Empty Mug, 3 PM: one text, under 160 characters.

The joke is built from three beats so the voice stays clear:
1. The mug identifies itself and stamps the time, 3pm.
2. A specific, visual embarrassment: the owner sipped air and
   frowned as if the mug had hidden the coffee.
3. The beg, paired with a small bargain that carries the laugh
   in the final words.

Only the Python standard library is used. The program validates
the finished text before writing it, so a future edit that breaks
the gate fails loudly here instead of silently in the sandbox.
"""

import os
import sys

MAX_CHARACTERS = 160
OUTPUT_PATH = "/output/entry.txt"

# Beat one: who is texting, and when. The mug has been empty for
# hours, which sets up its mild, thirsty indignation.
OPENING = "3pm. Your mug here, empty since 11."

# Beat two: the specific moment that makes it a joke rather than
# a generic complaint. The owner drank air and blamed the mug.
INCIDENT = "You just sipped air and frowned like I hid the coffee."

# Beat three: the refill request itself, softened by an offer to
# forget the whole incident. The last words carry the punch.
CLOSING = "Refill me and we'll pretend that never happened."


def build_text() -> str:
    """Join the three beats into one text message."""
    return " ".join([OPENING, INCIDENT, CLOSING])


def validate(text: str) -> None:
    """Check the text against the gate before anything is written."""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if "\n" in text or "\t" in text:
        raise ValueError("entry text must be a single text message")
    if text != text.strip() or "  " in text:
        raise ValueError("entry text must not have stray whitespace")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"entry text is {len(text)} characters, over the "
            f"{MAX_CHARACTERS} character limit"
        )
    # The brief asks for a mug begging for a refill, so both the
    # speaker and the request must survive any future rewrite.
    lowered = text.lower()
    for required in ("mug", "refill", "3pm"):
        if required not in lowered:
            raise ValueError(f"entry text is missing {required!r}")
    text.encode("utf-8")  # raises if the text cannot be UTF-8


def main() -> int:
    text = build_text()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
