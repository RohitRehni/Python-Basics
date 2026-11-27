"""
Topic: contextlib_demo | Concept: context-managers | Stage: 03-advanced
Run:   python3 03-advanced/context-managers/contextlib_demo.py

Explore:
* @contextmanager: write a manager as a generator with one yield
* try / finally around the yield for cleanup
* suppress, redirect_stdout, chdir (3.11+)
* ExitStack for a number of managers known only at runtime
"""

import io
import os
import tempfile
from contextlib import ExitStack, chdir, contextmanager, redirect_stdout, suppress


@contextmanager
def tag(name: str):
    print(f"<{name}>")
    try:
        yield name.upper()
    finally:
        print(f"</{name}>")


@contextmanager
def opened(label: str, log: list):
    log.append(f"open {label}")
    try:
        yield label
    finally:
        log.append(f"close {label}")


def main() -> None:
    print("Topic: contextlib")

    with tag("p") as upper:
        print(f"  inside, got {upper!r}")

    with suppress(FileNotFoundError):
        os.remove("/no/such/file/here")
    print("suppress() hid FileNotFoundError")

    buffer = io.StringIO()
    with redirect_stdout(buffer):
        print("this goes into the buffer")
    print(f"captured: {buffer.getvalue().strip()!r}")

    with tempfile.TemporaryDirectory() as tmp, chdir(tmp):
        print(f"chdir: now inside a temp folder: {os.getcwd() == os.path.realpath(tmp)}")

    log: list[str] = []
    with ExitStack() as stack:
        names = [stack.enter_context(opened(f"file{i}", log)) for i in range(3)]
        log.append(f"using {names}")
    print("ExitStack log:")
    for line in log:
        print(f"  {line}")


if __name__ == "__main__":
    main()
