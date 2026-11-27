"""
Topic: itertools_demo | Concept: iterators-generators | Stage: 02-intermediate
Run:   python3 02-intermediate/iterators-generators/itertools_demo.py

Explore:
* count, cycle, repeat: infinite iterators (use with islice)
* chain, islice, accumulate, batched (3.12+)
* groupby: groups CONSECUTIVE equal keys, so sort first
* product, permutations, combinations
"""

from itertools import (
    accumulate,
    batched,
    chain,
    combinations,
    count,
    cycle,
    groupby,
    islice,
    permutations,
    product,
)


def main() -> None:
    print("Topic: itertools")

    print(f"count(10, 5) first 4 = {list(islice(count(10, 5), 4))}")
    print(f"cycle('ab') first 5  = {list(islice(cycle('ab'), 5))}")
    print(f"chain = {list(chain([1, 2], (3,), 'xy'))}")
    print(f"running total = {list(accumulate([1, 2, 3, 4]))}")
    print(f"batched(range(7), 3) = {list(batched(range(7), 3))}")

    words = sorted(["apple", "avocado", "banana", "blueberry", "cherry"], key=lambda w: w[0])
    for letter, group in groupby(words, key=lambda w: w[0]):
        print(f"  {letter}: {list(group)}")

    print(f"product('ab', [1, 2]) = {list(product('ab', [1, 2]))}")
    print(f"permutations('abc', 2) = {[''.join(p) for p in permutations('abc', 2)]}")
    print(f"combinations('abcd', 2) = {[''.join(c) for c in combinations('abcd', 2)]}")


if __name__ == "__main__":
    main()
