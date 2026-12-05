"""Indonesia in One Line — entry writer.

Writes a single 180-character line promoting Indonesia (a Yogyakarta satay
stall: charcoal smoke, one bite, and the urge to see the next island) to
$MAKEFUN_OUTPUT_DIR/entry.txt, gated to the competition's 1-280 characters.
"""

import os
from pathlib import Path

ENTRY = (
    "In Yogyakarta the satay man fans his charcoal until the smoke finds you "
    "two streets away; one bite of chicken, peanut and lime and you are "
    "already planning which island comes next."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.strip(), "entry is only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(text, encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
