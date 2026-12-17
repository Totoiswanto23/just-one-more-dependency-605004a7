"""Write the one-line dependency excuse to entry.txt (1-200 chars).

The excuse: one tiny three-line helper whose 412 transitive
dependencies are emotional-support animals, the abandoned
one from 2016 paying rent in CVEs.
"""

import os
from pathlib import Path

ENTRY = (
    "I just need one tiny three-line helper; its 412 transitive "
    "dependencies are emotional-support animals, and the "
    "abandoned one from 2016 pays rent in CVEs."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
