"""
Topic: threading_demo | Concept: concurrency | Stage: 03-advanced
Run:   python3 03-advanced/concurrency/threading_demo.py

Explore:
* Thread(target=..., args=...), start() and join()
* Threads help with waiting (network, disk), not with CPU work, on the default
  GIL build of CPython
* Race conditions: counter += 1 is read, add, write, and threads can interleave
* Lock to protect shared state; `with lock:` releases it for you
* queue.Queue: a thread-safe way to hand work between threads
"""

import queue
import threading
import time


def download(name: str, results: list) -> None:
    time.sleep(0.1)  # pretend to wait on the network
    results.append(name)


def main() -> None:
    print("Topic: threading")

    results: list[str] = []
    start = time.perf_counter()
    threads = [threading.Thread(target=download, args=(f"file{i}", results)) for i in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    elapsed = time.perf_counter() - start
    print(f"5 downloads of 0.1 s each finished in {elapsed:.2f} s: {sorted(results)}")

    counter = 0
    lock = threading.Lock()

    def increment(times: int) -> None:
        nonlocal counter
        for _ in range(times):
            with lock:
                counter += 1

    workers = [threading.Thread(target=increment, args=(10_000,)) for _ in range(4)]
    for t in workers:
        t.start()
    for t in workers:
        t.join()
    print(f"counter with a lock = {counter} (expected 40000)")

    jobs: queue.Queue[int | None] = queue.Queue()
    done: list[str] = []

    def worker() -> None:
        while (job := jobs.get()) is not None:
            done.append(f"{threading.current_thread().name}:{job * job}")

    pool = [threading.Thread(target=worker, name=f"w{i}") for i in range(2)]
    for t in pool:
        t.start()
    for n in range(1, 6):
        jobs.put(n)
    for _ in pool:
        jobs.put(None)  # one stop signal per worker
    for t in pool:
        t.join()
    print(f"queue processed {len(done)} jobs: {sorted(int(d.split(':')[1]) for d in done)}")


if __name__ == "__main__":
    main()
