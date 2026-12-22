"""Gift-tag entry: the ladder leaves a note for Dad.

The humour is in the deadpan handoff. The ladder claims authorship,
reports the lights are now in the gutter, and outsources any
further questions to the roof, as if that settled the matter.
"""

from pathlib import Path

TAG_TEXT = " ".join(
    [
        "To: Dad.",
        "From: the ladder.",
        "The lights are in the gutter now.",
        "Ask the roof.",
    ]
)


def verify_tag(text):
    """Keep the tag to one trimmed line of at most 120 characters."""
    if not text or text != text.strip() or "\n" in text:
        raise ValueError("tag must be a single trimmed line")
    if len(text) > 120:
        raise ValueError("tag is longer than the 120 character gate")
    for fragment in ("the ladder", "gutter", "Ask the roof"):
        if fragment not in text:
            raise ValueError(f"tag lost its fragment: {fragment}")
    return text


def main():
    verify_tag(TAG_TEXT)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TAG_TEXT + "\n", encoding="utf-8")
    print(TAG_TEXT)


if __name__ == "__main__":
    main()
