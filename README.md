# Python Learning and Modules

A structured Python learning journey, laid out like Go-basics. Stages 01-04 use
only the standard library; 05-integrations adds a few packages and local services.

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
├── 04-dsa/                        # all from scratch, each lesson asserts against the stdlib
│   ├── searching/                 # linear_search.py, binary_search.py
│   ├── sorting/                   # simple_sorts.py, merge_sort.py, quick_sort.py
│   ├── linked-lists/              # singly_linked_list.py, doubly_linked_list.py (LRU cache)
│   ├── stacks-queues/             # stack_brackets.py, queue_deque.py
│   ├── hash-tables/               # hash_map_impl.py
│   ├── trees/                     # binary_search_tree.py, tree_traversals.py
│   ├── heaps/                     # min_heap.py
│   ├── graphs/                    # bfs_dfs.py, dijkstra.py, topological_sort.py
│   ├── dynamic-programming/       # fibonacci_memo.py, knapsack.py, longest_common_subsequence.py
│   ├── backtracking/              # permutations_subsets.py, n_queens.py
│   └── techniques/                # two_pointers.py, sliding_window.py
└── 05-integrations/
    ├── compose.yaml               # local Postgres + Redis (shared with the other learning repos)
    ├── requirements.txt           # psycopg, redis, requests, beautifulsoup4
    ├── database/                  # postgres_crud.py, transactions.py, sqlite_basics.py
    ├── redis/                     # redis_basics.py, redis_cache.py
    ├── http/                      # http_client.py, rest_api.py
    ├── json/                      # json_encoding.py
    ├── scraping/                  # scrape_pages.py (local fake catalogue, pagination, robots.txt)
    └── capstone/
        └── notes_api/             # multi-file: main.py, store.py (Postgres), cache.py (Redis), server.py (HTTP)
```

## How to Run

### Run a lesson

Run any lesson from the repo root:

```bash
python3 01-basics/variables/variables.py
python3 02-intermediate/classes/inheritance.py
python3 03-advanced/async/gather_tasks.py
python3 04-dsa/graphs/dijkstra.py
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

## 05-integrations: setup

### 1. Virtual environment

The integration lessons use third-party packages. Install them into a `.venv`
at the repo root (it is git-ignored):

```bash
python3 -m venv .venv
.venv/bin/pip install -r 05-integrations/requirements.txt
```

Then run those lessons with the venv's Python (or `source .venv/bin/activate`
first and use `python`):

```bash
.venv/bin/python 05-integrations/redis/redis_cache.py
.venv/bin/python 05-integrations/capstone/notes_api/main.py
```

`sqlite_basics.py`, `rest_api.py` and `json_encoding.py` are stdlib only and
also run with plain `python3`. If a package is missing, a lesson prints the
`pip install` command and exits with status 1.

### 2. Services (Postgres and Redis)

`05-integrations/compose.yaml` starts a throwaway Postgres 16 and Redis. It is
the same file in Go-basics, Rust-Basics, Python-Basics and OOPerl-basics, so
one running stack serves all four repos.

```bash
docker compose -f 05-integrations/compose.yaml up -d --wait   # start
docker compose -f 05-integrations/compose.yaml down           # stop (data is wiped)
```

| Service | Address | Environment variable (default) |
|---|---|---|
| Postgres | `127.0.0.1:55432`, user/password/db `learning` | `DATABASE_URL=postgresql://learning:learning@127.0.0.1:55432/learning` |
| Redis | `127.0.0.1:56379` | `REDIS_URL=redis://127.0.0.1:56379/0` |

The ports differ from the usual 5432/6379 so they never touch another local
Postgres or Redis. Data lives in memory (tmpfs), so every restart starts empty.
Python lessons use tables named `py_*` and Redis keys `py:*`, and clean them up
on exit, so they can be rerun any time. If a service is down, a lesson prints
the `docker compose ... up` command and exits with status 1.

The HTTP and scraping lessons start their own server on `127.0.0.1` and never
use the internet.

## Learning Path

1. **01-basics**: Variables, Types, Operators, Control Flow, Functions, Strings, Collections.
2. **02-intermediate**: Classes and OOP, Exceptions, Modules and packages, Comprehensions, Iterators and generators, File I/O, Testing.
3. **03-advanced**: Decorators, Context managers, Type hints and generics, Threads and processes, asyncio, Functional tools, the Object model.
4. **04-dsa**: Searching, Sorting, Linked lists, Stacks and queues, Hash tables, Trees, Heaps, Graphs (BFS/DFS, Dijkstra, topological sort), Dynamic programming, Backtracking, Two pointers and sliding window.
5. **05-integrations**: Postgres (CRUD, transactions), SQLite, Redis (basics, cache-aside), HTTP client and REST server, JSON encoding, Web scraping, and a capstone notes API combining all of them.

## Requirements

- Python 3.12+ (03-advanced uses the 3.12 `type` statement and generic syntax,
  `itertools.batched`, `asyncio.TaskGroup` and `except*`)
- Built and tested with Python 3.14
- For 05-integrations: Docker (for `compose.yaml`) and the packages in
  `05-integrations/requirements.txt`
