#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line review of its human to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output). Gate: UTF-8 text, 1-120 chars,
a single non-blank line.
"""

import os
import stat

ENTRY = "He locks the bathroom door like it holds state secrets. I slide my paw under it and wait for the apology."


def main():
    text = ENTRY
    assert isinstance(text, str) and text.strip(), "entry must be non-blank"
    assert 1 <= len(text) <= 120, f"entry must be 1-120 chars, got {len(text)}"
    assert "\n" not in text.strip(), "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "readback mismatch"
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"entry.txt mode must be 0644, got {oct(mode)}"


if __name__ == "__main__":
    main()
