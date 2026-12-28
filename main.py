"""Monday lid-tapping negotiation, as explained by the machine itself.

The premise is simple: nobody asked the beans how their weekend went,
and the beans have now organized. This module delivers the machine's
official one-line statement on the resulting Monday slowdown.
"""

from pathlib import Path

# The machine's statement, delivered with a straight face and a slow drip.
UNIONIZED_BEANS_STATEMENT = (
    "Sorry, the beans came back unionized from the weekend and now "
    "Monday starts whenever the first mug stops tapping my lid."
)

ENTRY_DESTINATION = Path("/output/entry.txt")


def brew_the_excuse() -> str:
    """Return the excuse exactly as the machine would mutter it."""
    return UNIONIZED_BEANS_STATEMENT


def serve_one_line() -> None:
    """Write the statement to the entry file and announce it aloud."""
    statement = brew_the_excuse()
    assert "\n" not in statement, "the machine gets one line, no encore"
    assert len(statement) <= 160, "the excuse must fit the contest limit"
    ENTRY_DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_DESTINATION.write_text(statement + "\n", encoding="utf-8")
    print(statement)


if __name__ == "__main__":
    serve_one_line()
