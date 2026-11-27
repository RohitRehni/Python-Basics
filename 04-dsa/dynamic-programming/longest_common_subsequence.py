"""
Topic: longest_common_subsequence | Concept: dynamic-programming | Stage: 04-dsa
Run:   python3 04-dsa/dynamic-programming/longest_common_subsequence.py

Explore:
* A subsequence keeps order but may skip characters ("ace" in "abcde")
* dp[i][j] = LCS length of a[:i] and b[:j]; O(len(a) * len(b))
* Characters match: dp[i-1][j-1] + 1, otherwise max(left, up)
* Edit (Levenshtein) distance uses the same kind of table
* Used by diff tools to line up changed files
"""

import difflib


def lcs(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    out, i, j = [], len(a), len(b)
    while i and j:
        if a[i - 1] == b[j - 1]:
            out.append(a[i - 1])
            i, j = i - 1, j - 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(out))


def edit_distance(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        cur = [i]
        for j, cb in enumerate(b, start=1):
            cur.append(min(prev[j] + 1,                 # delete
                           cur[j - 1] + 1,              # insert
                           prev[j - 1] + (ca != cb)))   # replace / keep
        prev = cur
    return prev[-1]


def is_subsequence(small, big):
    it = iter(big)
    return all(ch in it for ch in small)


def main() -> None:
    print("Topic: longest common subsequence")
    for a, b in [("ABCBDAB", "BDCABA"), ("kitten", "sitting"), ("abc", "xyz")]:
        common = lcs(a, b)
        print(f"lcs({a!r}, {b!r}) = {common!r} (length {len(common)}), "
              f"edit distance = {edit_distance(a, b)}")
        assert is_subsequence(common, a) and is_subsequence(common, b)
    assert len(lcs("ABCBDAB", "BDCABA")) == 4
    assert edit_distance("kitten", "sitting") == 3

    old = ["import os", "def main():", "    print('hi')", "main()"]
    new = ["import os", "import sys", "def main():", "    print('hello')", "main()"]
    print("diff of two small files:")
    for line in difflib.unified_diff(old, new, "old.py", "new.py", lineterm="", n=0):
        print(f"  {line}")
    print("all checks passed")


if __name__ == "__main__":
    main()
