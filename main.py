#!/usr/bin/env python3
"""Write one funny excuse for missing a deadline to /output/entry.txt.

Entry for the make.fun bounty "Best Excuse Wins"
($2, https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one sentence, at most 140
characters, the funniest excuse for missing a deadline, judged pairwise
with specific, unexpected and sayable-out-loud lines doing best. The
excuse is one very specific, very human disaster (a toddler renaming
the final draft and emailing it to the boss) told flatly, so it reads
like something a real person would actually say out loud.
"""

import os
from pathlib import Path

LINE = (
    "I was on time until my toddler renamed the final draft 'poop' "
    "and emailed it to my boss before I could stop him."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
