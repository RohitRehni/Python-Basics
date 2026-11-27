"""
Topic: pathlib_demo | Concept: file-io | Stage: 02-intermediate
Run:   python3 02-intermediate/file-io/pathlib_demo.py

Explore:
* Path objects and the / operator to join parts
* .name, .stem, .suffix, .parent
* exists(), is_file(), is_dir(), mkdir(parents=True, exist_ok=True)
* read_text() / write_text() for quick small files
* glob("*.txt") and rglob() to find files
This lesson writes only inside a temporary folder that is deleted at the end.
"""

import tempfile
from pathlib import Path


def main() -> None:
    print("Topic: pathlib")

    p = Path("reports") / "2026" / "summary.final.txt"
    print(f"path = {p}")
    print(f"name = {p.name}, stem = {p.stem}, suffix = {p.suffix}, suffixes = {p.suffixes}")
    print(f"parent = {p.parent}, parts = {p.parts}")
    print(f"with_suffix('.md') = {p.with_suffix('.md')}")

    print(f"this lesson file exists: {Path(__file__).is_file()}")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "logs" / "old").mkdir(parents=True, exist_ok=True)
        (root / "logs" / "app.txt").write_text("started\n", encoding="utf-8")
        (root / "logs" / "old" / "app-1.txt").write_text("older\n", encoding="utf-8")
        (root / "logs" / "data.csv").write_text("a,b\n", encoding="utf-8")

        print(f"glob('*.txt') in logs = {sorted(f.name for f in (root / 'logs').glob('*.txt'))}")
        print(f"rglob('*.txt') = {sorted(str(f.relative_to(root)) for f in root.rglob('*.txt'))}")
        print(f"read_text = {(root / 'logs' / 'app.txt').read_text(encoding='utf-8').strip()!r}")
        print(f"is_dir(logs/old) = {(root / 'logs' / 'old').is_dir()}")


if __name__ == "__main__":
    main()
