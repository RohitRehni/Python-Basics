"""
Topic: futures_demo | Concept: concurrency | Stage: 03-advanced
Run:   python3 03-advanced/concurrency/futures_demo.py

Explore:
* concurrent.futures: one API for threads and processes
* ThreadPoolExecutor for waiting work, ProcessPoolExecutor for CPU work
* executor.map keeps input order; submit() returns a Future
* as_completed() yields futures as they finish (fastest first)
* future.result() re-raises an exception from the worker
"""

import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed


def fetch(delay: float) -> str:
    time.sleep(delay)
    if delay == 0.0:
        raise ValueError("bad url")
    return f"done after {delay:.2f}s"


def cube(n: int) -> int:
    return n**3


def main() -> None:
    print("Topic: concurrent.futures")

    delays = [0.2, 0.05, 0.1]
    with ThreadPoolExecutor(max_workers=3) as pool:
        print(f"map (input order) = {list(pool.map(fetch, delays))}")

        futures = {pool.submit(fetch, d): d for d in delays + [0.0]}
        for future in as_completed(futures):
            try:
                print(f"  as_completed: {future.result()}")
            except ValueError as err:
                print(f"  as_completed: delay {futures[future]} raised {err!r}")

    with ProcessPoolExecutor(max_workers=2) as pool:
        print(f"process pool cubes = {list(pool.map(cube, range(6)))}")


if __name__ == "__main__":
    main()
