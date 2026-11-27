"""
Topic: n_queens | Concept: backtracking | Stage: 04-dsa
Run:   python3 04-dsa/backtracking/n_queens.py

Explore:
* Place n queens on an n x n board so none attack each other
* One queen per row: try each column, backtrack on conflict
* O(1) conflict checks with sets of used columns and diagonals
  (row - col is constant on one diagonal, row + col on the other)
* Exponential in the worst case, but pruning cuts most branches
"""

KNOWN_COUNTS = {1: 1, 2: 0, 3: 0, 4: 2, 5: 10, 6: 4, 7: 40, 8: 92}


def solve_n_queens(n):
    solutions = []
    cols, diag1, diag2 = set(), set(), set()
    placement = []

    def place(row):
        if row == n:
            solutions.append(list(placement))
            return
        for col in range(n):
            if col in cols or row - col in diag1 or row + col in diag2:
                continue
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            placement.append(col)
            place(row + 1)
            placement.pop()
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)
    place(0)
    return solutions


def draw(placement):
    n = len(placement)
    return "\n".join("  " + " ".join("Q" if c == col else "." for c in range(n))
                     for col in placement)


def main() -> None:
    print("Topic: N-Queens")
    first = solve_n_queens(8)[0]
    print(f"first 8-queens solution (column per row): {first}")
    print(draw(first))
    for n, expected in KNOWN_COUNTS.items():
        count = len(solve_n_queens(n))
        assert count == expected
        print(f"n = {n}: {count} solutions")
    print("all checks passed (matches the known counts)")


if __name__ == "__main__":
    main()
