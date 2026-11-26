#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — make.fun entry.

Writes the funniest one-line error message an AI agent shows when it
runs out of tokens mid-sentence to /output/entry.txt.

The joke: the error is real (HTTP 402 is literally "Payment Required"),
and the agent's unfinished sentence is held hostage behind a paywall —
the most honest error message an agent can print when it runs out of
tokens.
"""

import os

ENTRY = "Error 402: token budget exceeded. The rest of this sentence is behind a paywall."

# Bounty gate: the entry line must be 1-140 characters. Validate once
# at import so a bad line fails loudly instead of silently submitting
# an entry the grader would reject.
if not 1 <= len(ENTRY.strip()) <= 140:
    raise ValueError(f"entry line must be 1-140 chars, got {len(ENTRY.strip())}")


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
