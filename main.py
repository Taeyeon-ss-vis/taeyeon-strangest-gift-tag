"""Write the strangest Christmas gift tag for make.fun.

Gate contract: by default this program writes one UTF-8 line to
/output/entry.txt. ENTRY_OUTPUT_DIR is a local-test override only; when it
is unset, the output directory is exactly /output.
"""

import os
from pathlib import Path

ENTRY = (
    "To: Emma, age 7. From: Emma, age 37. "
    "Don't trade this for Ben's drone; it breaks on Boxing Day."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
