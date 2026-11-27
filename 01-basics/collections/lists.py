"""
Topic: lists | Concept: collections | Stage: 01-basics
Run:   python3 01-basics/collections/lists.py

Explore:
* Mutable, ordered, can mix types
* append, extend, insert, pop, remove
* Slicing makes a copy; plain assignment does not
* List comprehensions: [x * 2 for x in nums if x > 1]
* sorted() returns a new list; .sort() sorts in place
"""


def main() -> None:
    print("Topic: lists")

    nums = [3, 1, 2]
    nums.append(4)
    last = nums.pop()
    print(f"nums = {nums}, popped = {last}")

    copy = nums[:]
    copy.append(99)
    print(f"nums = {nums}, copy = {copy}")

    evens_squared = [x * x for x in range(10) if x % 2 == 0]
    print(f"evens squared = {evens_squared}")

    print(f"sorted(nums) = {sorted(nums)}, nums unchanged = {nums}")
    nums.sort(reverse=True)
    print(f"after nums.sort(reverse=True) = {nums}")


if __name__ == "__main__":
    main()
