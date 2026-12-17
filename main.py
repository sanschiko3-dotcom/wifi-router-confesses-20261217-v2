"""One line, one sentence: a Wi-Fi router finally confesses why it
dies at the worst moment every night. Gate: 1-280 characters.
"""

import os
from pathlib import Path

MAX_CHARS = 280

# Final: specific worst moment (mid-boss-fight, nightly), absurd
# motive (the fridge bribes it with cold air), deadpan grudge about
# dust and being kicked under the TV stand. One sentence, no mercy.
TEXT = (
    "I reboot mid-boss-fight every night because the fridge bribes "
    "me with cold air, and all you offer is dust and being kicked "
    "under the TV stand."
)

assert "\n" not in TEXT
assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
