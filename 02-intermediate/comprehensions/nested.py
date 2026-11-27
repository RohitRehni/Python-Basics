"""
Topic: nested | Concept: comprehensions | Stage: 02-intermediate
Run:   python3 02-intermediate/comprehensions/nested.py

Explore:
* Several for clauses read left to right, like nested loops
* Flattening a list of lists
* Building a 2D grid (and the [[0] * 3] * 3 aliasing trap)
* Transposing a matrix, and zip(*matrix) as the shortcut
* When a plain loop is clearer than a deep comprehension
"""


def main() -> None:
    print("Topic: nested comprehensions")

    pairs = [(x, y) for x in range(3) for y in "ab"]
    print(f"pairs = {pairs}")

    matrix = [[1, 2, 3], [4, 5, 6]]
    print(f"flatten = {[n for row in matrix for n in row]}")
    print(f"transpose = {[[row[i] for row in matrix] for i in range(3)]}")
    print(f"zip(*matrix) = {[list(col) for col in zip(*matrix)]}")

    bad = [[0] * 3] * 3  # three references to the SAME inner list
    bad[0][0] = 1
    good = [[0] * 3 for _ in range(3)]
    good[0][0] = 1
    print(f"aliased grid = {bad}")
    print(f"proper grid  = {good}")

    table = [[f"{r}x{c}={r * c}" for c in range(1, 4)] for r in range(1, 3)]
    for row in table:
        print("  " + "  ".join(row))


if __name__ == "__main__":
    main()
