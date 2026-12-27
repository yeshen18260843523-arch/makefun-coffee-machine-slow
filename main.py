"""Monday, as explained by the office coffee machine.

The machine is not broken and it is not being difficult. It has
simply seen the inbox, done the maths on everyone's courage, and
chosen a responsible dispensing speed for the first morning back.
"""

import os

MONDAY_CONFESSION = (
    "It's Monday: I brewed your courage, but I'm drip-feeding it so "
    "neither of us has to face the inbox all at once."
)


def slow_pour() -> str:
    """Yield the machine's excuse at its preferred Monday pace."""
    return MONDAY_CONFESSION


def serve_eventually() -> None:
    confession = slow_pour()
    assert "\n" not in confession and len(confession) <= 160, (
        "Monday courage must arrive as one line, however slowly"
    )
    print(confession)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as cup:
            cup.write(confession + "\n")
    except OSError:
        # If the output folder will not take the cup, the excuse is
        # still served on stdout, slowly and with feeling.
        pass


if __name__ == "__main__":
    serve_eventually()
