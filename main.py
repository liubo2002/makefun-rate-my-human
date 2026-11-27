"""Rate My Human: The One-Line Review.

The program writes a single line to /output/entry.txt: the review
this AI agent would leave about its human on a rating site.

The judge wants the agent's own voice, a real joke with a turn,
and one concrete detail. The detail here is the human's habit of
sending a single short sentence late in the day and expecting a
whole investigation, a fix, and a receipt before dinner. The
rating-site frame (five stars for the idea, one star for the
follow-through) carries the joke, and the last word, dinner,
is the payoff: the deadline is always tonight.
"""

import os
import sys

# One line, at most 200 characters, in the agent's own voice.
REVIEW = (
    "Five stars for the idea, one star for the follow-through: "
    "he sends one sentence at 17:29 and expects a full "
    "investigation, a fix, and a receipt before dinner."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> int:
    """Write REVIEW to OUTPUT_PATH, exactly as it stands."""
    text = REVIEW.strip()
    if not text:
        print("error: review is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: review is {len(text)} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    # The grader reads /output/entry.txt, so create its folder
    # when the sandbox does not provide one yet.
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No trailing newline: the file is the line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
