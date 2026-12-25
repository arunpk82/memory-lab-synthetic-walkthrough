"""A small offline teaching example, not a production memory engine."""
import argparse
from dataclasses import dataclass


@dataclass(frozen=True)
class Note:
    location: str
    topic: str


PRIOR = Note("Cabinet A", "where the spare microscope slides are stored")
CURRENT = Note("Cabinet B", "where the spare microscope slides are stored")
QUESTION = "Where are the spare microscope slides now?"


def walk(current_note_verified: bool) -> tuple[str, ...]:
    """Select from two fixed notes. No model, network, or persistent writes."""
    chosen = CURRENT if current_note_verified else None
    return (
        f"1. Ask: {QUESTION}",
        f"2. Retrieve prior note: {PRIOR.location} (before the reorganization).",
        f"3. Retrieve new note: {CURRENT.location} (after the reorganization).",
        "4. Check source: current inventory verified."
        if current_note_verified else "4. Check source: current inventory not verified.",
        f"5. Answer: {chosen.location}. Evidence: verified current inventory note."
        if chosen else "5. Defer: neither note establishes the current location. Check the inventory.",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--case", choices=("both", "verified", "unverified"), default="both",
        help="Choose the fixture condition to show.",
    )
    mode = parser.parse_args().case
    for label, verified in (("Verified current note", True), ("Unverified current note", False)):
        if mode != "both" and verified != (mode == "verified"):
            continue
        print(label)
        print(*walk(verified), sep="\n")
        print()


if __name__ == "__main__":
    main()
