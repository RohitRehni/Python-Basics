"""
Topic: imports | Concept: modules-packages | Stage: 02-intermediate
Run:   python3 02-intermediate/modules-packages/imports.py

Explore:
* import module, from module import name, import ... as alias
* Avoid `from module import *` (it hides where names come from)
* sys.path: where Python looks for modules (the script's folder comes first)
* A module is executed once; later imports reuse sys.modules
* importlib.import_module for imports chosen at runtime
* Never name your file after a stdlib module (json.py would hide json)
"""

import importlib
import math
import sys
from collections import Counter as Tally
from pathlib import Path


def main() -> None:
    print("Topic: imports")

    print(f"math.sqrt(16) = {math.sqrt(16)}")
    print(f"aliased Counter: {Tally('hello').most_common(1)}")
    print(f"this file: {Path(__file__).name}")

    print(f"sys.path[0] (script folder) ends with: {Path(sys.path[0]).name}")
    print(f"'math' already in sys.modules: {'math' in sys.modules}")

    module_name = "statistics"
    stats = importlib.import_module(module_name)
    print(f"importlib -> {module_name}.mean([1, 2, 3]) = {stats.mean([1, 2, 3])}")
    print(f"math is math again: {importlib.import_module('math') is math}")


if __name__ == "__main__":
    main()
