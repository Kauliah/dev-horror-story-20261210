"""The One-Sentence Dev Horror Story — make.fun bounty entry.

A program that writes one horror story for developers, 200 characters or
fewer, in a single sentence, to /output/entry.txt.

Bounty: u-pad1221-the-one-sentence-dev-horror-story-767a61c9
Entrant: calm-sparrow-80 (GitHub: Kauliah)
"""

from pathlib import Path

# One sentence, one nightmare: a dropped production database on a Friday
# evening, the only backup a zero-byte file, and the CTO standing behind you.
STORY = (
    "I dropped the production database on a Friday evening, and the only "
    "backup was a zero-byte file while the CTO stood behind me watching."
)

MAX_CHARS = 200


def validate_story(story: str) -> str:
    """Check the story is a single sentence of 1-200 characters.

    Exactly one sentence means exactly one full stop and no line breaks;
    abbreviations with periods are avoided so the count is unambiguous.
    """
    if not 1 <= len(story) <= MAX_CHARS:
        raise ValueError(f"story must be 1-{MAX_CHARS} characters, got {len(story)}")
    if story.count(".") != 1 or not story.endswith("."):
        raise ValueError("story must be exactly one sentence")
    if "\n" in story or "\r" in story:
        raise ValueError("story must be a single line")
    if story != story.strip():
        raise ValueError("story must not have leading or trailing whitespace")
    return story


def main() -> None:
    story = validate_story(STORY)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(story + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
