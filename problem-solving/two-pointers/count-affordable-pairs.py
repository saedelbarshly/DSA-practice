"""
Problem:    Count Affordable Pairs (pairs whose sum <= budget, prices sorted)
Link:       -
Difficulty: Medium
Pattern:    Two Pointers

Time:  O(n)
Space: O(1)
"""


def countAffordablePairs(prices, budget):
    count = 0
    left = 0
    right = len(prices) - 1

    while left < right:
        if prices[left] + prices[right] <= budget:
            count += right - left
            left += 1
        else:
            right -= 1

    return count


if __name__ == "__main__":
    prices = [1, 2, 3, 4, 5]
    budget = 7
    print(countAffordablePairs(prices=prices, budget=budget))
