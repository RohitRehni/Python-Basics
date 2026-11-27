"""
Topic: async_basics | Concept: async | Stage: 03-advanced
Run:   python3 03-advanced/async/async_basics.py

Explore:
* async def makes a coroutine function; calling it returns a coroutine object
* await pauses until the awaited thing finishes, letting other tasks run
* asyncio.run() starts the event loop for the top-level coroutine
* Awaiting one by one is sequential; create_task() runs them concurrently
* Never call time.sleep() in async code; use await asyncio.sleep()
"""

import asyncio
import time


async def brew(item: str, seconds: float) -> str:
    print(f"  start {item}")
    await asyncio.sleep(seconds)
    print(f"  done  {item}")
    return item


async def main_async() -> None:
    coro = brew("tea", 0.01)
    print(f"calling brew() gives a {type(coro).__name__}; nothing ran yet")
    await coro

    start = time.perf_counter()
    await brew("coffee", 0.1)
    await brew("toast", 0.1)
    print(f"sequential awaits: {time.perf_counter() - start:.2f} s")

    start = time.perf_counter()
    task1 = asyncio.create_task(brew("coffee", 0.1))
    task2 = asyncio.create_task(brew("toast", 0.1))
    results = [await task1, await task2]
    print(f"tasks together: {time.perf_counter() - start:.2f} s -> {results}")


def main() -> None:
    print("Topic: async basics")
    asyncio.run(main_async())


if __name__ == "__main__":
    main()
