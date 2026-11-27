# Python Learning and Modules

A structured Python learning journey, laid out like Go-basics. Standard library only.

## Created
Generated on: 2026-11-27

## Project Structure

Each numbered folder is a learning stage. Inside a stage, every concept has its
own folder. A lesson is either one `.py` file, or (for multi-file lessons) a
folder with a `main.py` plus the modules it imports. Every lesson runs on its own.

```text
.
├── Python-Basics.code-workspace   # VS Code workspace file
├── README.md                      # This file
├── setup-python-learning.sh       # Script that generated 01-basics
├── new-lesson.sh                  # Adds a lesson (and a stage, if new)
├── 01-basics/
│   ├── variables/                 # variables.py
│   ├── data-types/                # data_types.py
│   ├── operators/                 # arithmetic_op.py, comparison_op.py
│   ├── control-flow/              # if_else.py, loops.py, match_case.py
│   ├── functions/                 # functions.py
│   ├── strings/                   # strings.py
│   └── collections/               # lists.py, dicts.py, tuples_sets.py
├── 02-intermediate/
│   ├── classes/                   # classes.py, inheritance.py, dunder_methods.py, dataclass_demo.py
│   │   └── bank_account/          # multi-file: main.py, account.py, errors.py
│   ├── exceptions/                # try_except.py, custom_exceptions.py
│   ├── modules-packages/          # imports.py, name_main.py
│   │   └── shop_demo/             # multi-file: main.py + shop/ package
│   │       └── shop/              #   __init__.py, inventory.py, pricing.py
│   ├── comprehensions/            # list_dict_set.py, nested.py
│   ├── iterators-generators/      # iter_protocol.py, generators.py, itertools_demo.py
│   ├── file-io/                   # read_write_text.py, json_csv.py, pathlib_demo.py
│   └── testing/                   # unittest_basics.py
└── 03-advanced/
    ├── decorators/                # function_decorators.py, decorators_with_args.py, wraps_demo.py
    ├── context-managers/          # with_statement.py, contextlib_demo.py
    ├── type-hints/                # annotations.py, generics_protocols.py
    ├── concurrency/               # threading_demo.py, multiprocessing_demo.py, futures_demo.py
    ├── async/                     # async_basics.py, gather_tasks.py
    ├── functional/                # partial_lru_cache.py, reduce_demo.py
    └── object-model/              # properties.py, descriptors.py, metaclasses.py
```

Stages `04-dsa` and `05-integrations` are planned but not created yet.

## How to Run

### Run a lesson

Run any lesson from the repo root:

```bash
python3 01-basics/variables/variables.py
python3 02-intermediate/classes/inheritance.py
python3 03-advanced/async/gather_tasks.py
```

### Run a multi-file lesson

Run its `main.py`; the other files in the folder are modules it imports:

```bash
python3 02-intermediate/classes/bank_account/main.py
python3 02-intermediate/modules-packages/shop_demo/main.py
```

This works because Python puts the folder of the script you run at the front of
`sys.path`, so sibling modules (`account.py`) and packages (`shop/`) import
directly. Don't run the helper modules themselves.

File-handling lessons write only inside a temporary folder that is deleted at
the end, so running lessons never adds files to the repo.

### Add a new lesson

```bash
./new-lesson.sh 01-basics operators bitwise_op
./new-lesson.sh --multi 02-intermediate classes library
```

The first creates `01-basics/operators/bitwise_op.py` from a starter template.
With `--multi` you get `02-intermediate/classes/library/main.py` and a
`helper.py` that it imports. Rename or replace the helper as the lesson grows.
A new stage folder is created automatically.

### Naming rules

- Lesson names are snake_case.
- **Never name a file after a standard library module** (`json.py`,
  `dataclasses.py`, `asyncio.py`, `typing.py` and so on). The script's folder
  comes first on `sys.path`, so your file would hide the real module. That is
  why the lessons use names like `dataclass_demo.py` and `itertools_demo.py`.

When a stage needs third-party packages (from `05-integrations` on), create a
virtual environment first: `python3 -m venv .venv && source .venv/bin/activate`.

## Learning Path

1. **01-basics**: Variables, Types, Operators, Control Flow, Functions, Strings, Collections.
2. **02-intermediate**: Classes and OOP, Exceptions, Modules and packages, Comprehensions, Iterators and generators, File I/O, Testing.
3. **03-advanced**: Decorators, Context managers, Type hints and generics, Threads and processes, asyncio, Functional tools, the Object model.
4. **04-dsa** (planned): Standard algorithms and data structures in Python.
5. **05-integrations** (planned): Connecting to external systems (SQL with psycopg, Redis, HTTP with requests/httpx).

## Requirements

- Python 3.12+ (03-advanced uses the 3.12 `type` statement and generic syntax,
  `itertools.batched`, `asyncio.TaskGroup` and `except*`)
- Built and tested with Python 3.14
