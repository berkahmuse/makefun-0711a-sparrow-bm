"""A tiny deterministic excuse dispenser.

The cat in this story treats dawn as a booking conflict: the alarm
wants a human awake, while she wants the warmest seat in the flat
kept perfectly still. She wins by sitting on the evidence.
"""

from pathlib import Path

LINE = (
    "My cat sat on my phone through all three alarms; "
    "6 a.m. is when my chest becomes her heated mattress."
)


def main() -> None:
    """Write the one-line entry, preferring the harness output path."""
    payload = LINE + "\n"
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(payload, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()
