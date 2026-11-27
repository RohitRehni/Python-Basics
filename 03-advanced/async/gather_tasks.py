"""
Topic: gather_tasks | Concept: async | Stage: 03-advanced
Run:   python3 03-advanced/async/gather_tasks.py

Explore:
* asyncio.gather() runs many coroutines and returns results in order
* return_exceptions=True collects errors instead of failing fast
* asyncio.timeout() (3.11+) cancels work that takes too long
* TaskGroup (3.11+): structured concurrency; one failure cancels the rest
* Semaphore to limit how many run at once
"""

import asyncio


async def fetch(url: str, delay: float) -> str:
    await asyncio.sleep(delay)
    if "bad" in url:
        raise ConnectionError(f"cannot reach {url}")
    return f"{url}: 200"


async def limited(sem: asyncio.Semaphore, n: int, active: list[int], peak: list[int]) -> int:
    async with sem:
        active[0] += 1
        peak[0] = max(peak[0], active[0])
        await asyncio.sleep(0.02)
        active[0] -= 1
        return n


async def main_async() -> None:
    results = await asyncio.gather(fetch("a.com", 0.05), fetch("b.com", 0.01))
    print(f"gather = {results}")

    mixed = await asyncio.gather(fetch("ok.com", 0.01), fetch("bad.com", 0.01), return_exceptions=True)
    print(f"gather(return_exceptions=True) = {mixed}")

    try:
        async with asyncio.timeout(0.05):
            await fetch("slow.com", 1)
    except TimeoutError:
        print("timeout: slow.com cancelled after 0.05 s")

    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(fetch("x.com", 0.2))
            tg.create_task(fetch("bad.com", 0.01))
    except* ConnectionError as group:
        print(f"TaskGroup failed, siblings cancelled: {[str(e) for e in group.exceptions]}")

    sem = asyncio.Semaphore(3)
    active, peak = [0], [0]
    done = await asyncio.gather(*(limited(sem, n, active, peak) for n in range(10)))
    print(f"semaphore ran {len(done)} jobs, at most {peak[0]} at once")


def main() -> None:
    print("Topic: gather, timeouts and task groups")
    asyncio.run(main_async())


if __name__ == "__main__":
    main()
