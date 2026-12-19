"""Ship the contest entry: copy line.txt to the grader's output directory.

The entry lives in line.txt beside this script, located through
Path(__file__) — never relative to the current working directory, because the
grader runs main.py from elsewhere. Its bytes are written verbatim to
entry.txt inside MAKEFUN_OUTPUT_DIR (default "/output"). The program is
deterministic: the same line.txt always produces the same bytes.
"""

import os
from pathlib import Path


def output_dir() -> Path:
    """Return the grader's output directory, honouring MAKEFUN_OUTPUT_DIR."""
    # The grader sets MAKEFUN_OUTPUT_DIR; /output is the standard fallback.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(text: str, out_dir: Path) -> Path:
    """Write text verbatim as UTF-8, then leave it world-readable (0644)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    dest.write_text(text, encoding="utf-8")
    # Every file left behind must be readable by everyone.
    dest.chmod(0o644)
    return dest


def main():
    # The entry sits beside this script; anchor on __file__ so the read is
    # CWD-independent.
    entry_path = Path(__file__).resolve().parent / "line.txt"
    write_entry(entry_path.read_text(encoding="utf-8"), output_dir())


if __name__ == "__main__":
    main()
