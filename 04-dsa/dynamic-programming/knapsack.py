"""
Topic: knapsack | Concept: dynamic-programming | Stage: 04-dsa
Run:   python3 04-dsa/dynamic-programming/knapsack.py

Explore:
* 0/1 knapsack: each item is taken once or not at all
* dp[i][w] = best value using the first i items with capacity w
* O(n * W) time and space; a 1-D array (iterate w downwards) needs O(W)
* Rebuild the chosen items by walking the table backwards
* Coin change (fewest coins) is the same idea with unlimited items
"""

import itertools

ITEMS = [("laptop", 3, 2000), ("camera", 1, 1500), ("guitar", 4, 3000),
         ("book", 1, 200), ("jacket", 2, 500)]  # (name, weight, value)


def knapsack(items, capacity):
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i, (_, weight, value) in enumerate(items, start=1):
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if weight <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - weight] + value)
    chosen, w = [], capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(items[i - 1][0])
            w -= items[i - 1][1]
    return dp[n][capacity], chosen[::-1]


def knapsack_1d(items, capacity):
    dp = [0] * (capacity + 1)
    for _, weight, value in items:
        for w in range(capacity, weight - 1, -1):
            dp[w] = max(dp[w], dp[w - weight] + value)
    return dp[capacity]


def brute_force(items, capacity):
    best = 0
    for r in range(len(items) + 1):
        for combo in itertools.combinations(items, r):
            if sum(i[1] for i in combo) <= capacity:
                best = max(best, sum(i[2] for i in combo))
    return best


def min_coins(coins, amount):
    dp = [0] + [float("inf")] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1


def main() -> None:
    print("Topic: 0/1 knapsack")
    for capacity in (4, 5, 7):
        value, chosen = knapsack(ITEMS, capacity)
        print(f"capacity {capacity}: best value {value:>5} with {chosen}")
        assert value == knapsack_1d(ITEMS, capacity) == brute_force(ITEMS, capacity)
    print(f"fewest coins for 63 with [1, 5, 10, 21, 25]: {min_coins([1, 5, 10, 21, 25], 63)}")
    assert min_coins([1, 5, 10, 21, 25], 63) == 3  # greedy would give 25+25+10+1+1+1 = 6 coins
    assert min_coins([2], 3) == -1
    print("all checks passed (matches brute force)")


if __name__ == "__main__":
    main()
