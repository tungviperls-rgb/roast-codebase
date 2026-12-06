"""Roast Your Codebase — one line, no mercy.

Writes a single-line roast of a codebase whose tests mock everything
(the database, the API, and the function under test itself) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
Stdlib only, no network. No trailing newline; file mode 0644.
"""

import os
import stat

LINE = (
    "The tests mock the database, the API, and the function under test \u2014 "
    "the only code this repo has never run is the code itself."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Confirm the mode took effect (umask could otherwise interfere),
    # and that the file round-trips byte-identically to the line.
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"unexpected entry.txt mode: {oct(mode)}"
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "entry.txt does not match the roast line"
    assert len(LINE) <= 180, f"line exceeds 180 chars: {len(LINE)}"
    print(LINE)


if __name__ == "__main__":
    main()
