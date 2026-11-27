"""
Topic: read_write_text | Concept: file-io | Stage: 02-intermediate
Run:   python3 02-intermediate/file-io/read_write_text.py

Explore:
* open() with `with` so the file always closes
* Modes: "w" (overwrite), "a" (append), "r" (read), "x" (create, fail if exists)
* Always pass encoding="utf-8" for text
* read(), readline(), and iterating line by line (memory friendly)
* Binary mode "rb"/"wb" works with bytes
This lesson writes only inside a temporary folder that is deleted at the end.
"""

import tempfile
from pathlib import Path


def main() -> None:
    print("Topic: reading and writing text files")

    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "notes.txt"

        with open(path, "w", encoding="utf-8") as f:
            f.write("first line\n")
            f.writelines(["second line\n", "third line\n"])

        with open(path, "a", encoding="utf-8") as f:
            print("appended with print()", file=f)

        with open(path, encoding="utf-8") as f:
            print(f"read() ->\n{f.read()}", end="")

        with open(path, encoding="utf-8") as f:
            for number, line in enumerate(f, start=1):
                print(f"  line {number}: {line.rstrip()}")

        try:
            open(path, "x", encoding="utf-8")
        except FileExistsError as err:
            print(f"mode 'x' -> FileExistsError: {err.strerror}")

        with open(path, "rb") as f:
            print(f"first 5 bytes = {f.read(5)!r}")

    print(f"temp folder removed: {not Path(tmp).exists()}")


if __name__ == "__main__":
    main()
