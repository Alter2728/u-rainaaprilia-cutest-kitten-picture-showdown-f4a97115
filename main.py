"""Write the pre-rendered kitten picture to the grader output path.

The image ships beside this program as entry.png (896x896 PNG,
1,009,629 bytes). Copying its bytes verbatim keeps every run
byte-identical and needs only the Python standard library, so the
sandbox grader requires no imaging packages.
"""

import os
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(source.read_bytes())


if __name__ == "__main__":
    main()
