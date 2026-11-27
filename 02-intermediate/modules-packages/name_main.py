"""
Topic: name_main | Concept: modules-packages | Stage: 02-intermediate
Run:   python3 02-intermediate/modules-packages/name_main.py

Explore:
* __name__ is "__main__" when a file is run, and the module name when imported
* Why every lesson ends with: if __name__ == "__main__": main()
* Top-level code runs on import, so keep it to definitions
* python3 -m package.module runs a module inside a package as a script
"""

import sys

print(f"[top level] this line runs on import too; __name__ = {__name__!r}")


def main() -> None:
    print("Topic: __name__ == '__main__'")
    print(f"__name__ = {__name__!r}")
    print(f"__file__ ends with: {__file__.rsplit('/', 1)[-1]}")

    # Import this very file as a module to see the other value of __name__.
    sys.path.insert(0, __file__.rsplit("/", 1)[0])
    import name_main as imported  # noqa: PLC0415

    print(f"imported module's __name__ = {imported.__name__!r}")
    print("main() of the imported copy did not run, because of the guard")


if __name__ == "__main__":
    main()
