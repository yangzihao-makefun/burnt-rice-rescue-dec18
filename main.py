#!/usr/bin/env python3
"""Save the burnt rice in three steps.

Order matters: stop the cooking, separate the
pale top layer without scraping (scraping is
how the burnt flavour spreads), then deodorise
with bread. Butter and salt at the end make
the rescued rice taste chosen, not salvaged.
"""

import os

LIMIT = 280  # gate cap for this bounty
STEPS = (
    "1. Off the heat: spoon the pale top rice into a clean bowl;",
    "never scrape the scorched bottom.",
    "2. Lay white bread on the rescued rice, cover 5 minutes to",
    "pull out the smoky smell.",
    "3. Fluff with a fork, add butter and a pinch of salt;",
    "serve the top layer, soak the pot separately.",
)


def text():
    line = " ".join(STEPS)
    assert len(line) <= LIMIT
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
