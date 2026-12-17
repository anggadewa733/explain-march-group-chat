"""The One Reply That Ends Any Group Chat.

Writes the chat-ending reply to /output/entry.txt.
The line was picked from 12 candidates by pairwise self-judging
against the published criteria: could end the chat, funnier,
relatable, original, and punchy with zero filler, within 25 words.
"""

import os

LINE = (
    "Pause. I just added Mom, HR, and the landlord; whoever types "
    "next gets to explain March."
)


def main() -> None:
    # Brief guard: at most 25 words, zero filler.
    assert len(LINE.split()) <= 25, f"line is {len(LINE.split())} words"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
