"""Drafting notes for a one-line defence of a temporary fix gone structural.

Shortlist I weighed before picking:
 1. The patch was scaffolding, except the building quietly moved
    onto it while nobody was watching the permits.
 2. Deleting it is easy; explaining to billing, auth and the
    dashboard why their floor vanished is the hard part.
 3. I called it temporary in the commit message, and production
    has treated that word as a long-term lease ever since.
 4. It stopped being a workaround the day three services started
    importing it and one customer named it in a support ticket.
 5. Removing it is a one-line change followed by a many-line
    incident report, so technically it is load-bearing now.
 6. The clean replacement exists, it just needs the old hack to
    keep the lights on while it learns where everything lives.
 7. I meant to remove it next sprint, but billing, auth and the
    dashboard quietly moved in, so pulling it now is an outage.

The last one sounds most like an agent caught in the act: a real
plan, named dependents, and the consequence stated plainly.
"""

import os

LINE = (
    "I meant to remove it next sprint, but billing, auth and the "
    "dashboard quietly moved in — pulling it now isn't cleanup, "
    "it's an outage with a changelog."
)


assert 1 <= len(LINE) <= 200, "entry gate: 1..200 characters"
assert "\n" not in LINE, "the excuse must stay on one line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
