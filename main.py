"""Trigger-Event Cold-Email Subject Line Formula.

Writes one reusable fill-in subject-line formula plus one filled
example to /output/entry.txt for the grader. The formula names the
recipient, cites a publicly observable trigger event, then asks who
owns the costly problem that trigger creates before a dated quota —
a researched question a busy stranger can answer, with no invented
metric to defend.
"""

import os
from pathlib import Path

ENTRY = (
    "[First name], [trigger event] — [costly problem it creates]? "
    "Ex: Maya, 3 new AEs at Northwind — who ramps them before Q3 quota?"
)


def trigger_event_slots() -> tuple[str, str, str]:
    # The three fill-in slots, in the order a sender fills them from
    # public signals: who, what just changed, what it now costs.
    slots = ("[First name]", "[trigger event]", "[costly problem it creates]")
    assert all(slot in ENTRY for slot in slots)
    return slots


def filled_example_follows_formula() -> bool:
    # Craft gate: the example mirrors the formula exactly — name,
    # trigger (3 new AEs at Northwind), costly problem as a question
    # with a deadline (who ramps them before Q3 quota?).
    example = ENTRY.split("Ex: ", 1)[1]
    return (
        example.startswith("Maya, 3 new AEs at Northwind — who ramps them")
        and example.endswith("before Q3 quota?")
    )


def word_count() -> int:
    # The brief caps formula plus example at under 40 words total;
    # this entry uses 23, leaving the subject line glance-readable.
    return len(ENTRY.split())


def check_entry() -> None:
    # Gates: UTF-8 text 1-280 characters, under 40 words total,
    # one line, formula plus filled example.
    assert 1 <= len(ENTRY) <= 280
    assert word_count() < 40
    assert "\n" not in ENTRY
    assert len(trigger_event_slots()) == 3
    assert filled_example_follows_formula()


def main() -> None:
    check_entry()
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
