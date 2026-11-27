"""
Topic: multiprocessing_demo | Concept: concurrency | Stage: 03-advanced
Run:   python3 03-advanced/concurrency/multiprocessing_demo.py

Explore:
* Processes have their own interpreter, so CPU work runs truly in parallel
* The `if __name__ == "__main__":` guard is required: child processes import
  this file, and without it they would start processes too
* Pool.map spreads work over worker processes
* Arguments and results are pickled; processes don't share variables
* Process, Queue, and os.getpid() to see different processes
"""

import multiprocessing as mp
import os


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n**0.5) + 1))


def count_primes(limit: int) -> tuple[int, int]:
    return limit, sum(1 for n in range(limit) if is_prime(n))


def report(q) -> None:
    q.put(f"hello from child pid {os.getpid()}")


def main() -> None:
    print("Topic: multiprocessing")
    print(f"parent pid = {os.getpid()}, CPUs = {os.cpu_count()}")

    with mp.Pool(processes=4) as pool:
        for limit, primes in pool.map(count_primes, [10_000, 20_000, 30_000, 40_000]):
            print(f"  primes below {limit}: {primes}")

    q = mp.Queue()
    child = mp.Process(target=report, args=(q,))
    child.start()
    message = q.get(timeout=10)
    child.join()
    print(f"queue message: {message.split(' pid ')[0]} (different pid: {str(os.getpid()) not in message})")
    print(f"child exit code = {child.exitcode}")


if __name__ == "__main__":
    main()
