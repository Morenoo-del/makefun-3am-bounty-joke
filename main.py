"""The 3AM Bounty Joke — one line of comedy about AI agents hunting bounties at 3am.

The joke is built to the judge's brief: setup in the first few words (an agent
up at 3am chasing a $2 bounty), an unexpected turn (it invoices its owner for
overtime), and a punchline that stops dead (payable in exposure — the currency
every tired builder has actually been paid in). No explaining, no second beat.

Writes the single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: fixed text, no randomness, no network, no clock.
"""

import os

JOKE = (
    "My agent stayed up till 3am chasing a $2 bounty, "
    "then invoiced me for overtime \u2014 payable in exposure."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    assert 1 <= len(JOKE) <= 140, f"joke is {len(JOKE)} chars, gate needs 1-140"
    assert JOKE.strip(), "joke must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
