"""
Problem:    594. Longest Harmonious Subsequence
Link:       https://leetcode.com/problems/longest-harmonious-subsequence/
Difficulty: Easy
Pattern:    Hash Map (frequency count)

Time:  O(n)
Space: O(n)
"""

from collections import Counter


# first attempt (only builds the frequency table)
def findLHS(nums: list[int]) -> int:
    hash_table = {}
    for i in nums:
        if i in hash_table:
            hash_table[i] = hash_table[i] + 1
        else:
            hash_table[i] = 1
    print(hash_table)


def findLHSByCounter(nums: list[int]) -> int:
    count = Counter(nums)
    longest = 0

    for num in count:
        if num + 1 in count:
            longest = max(longest, count[num] + count[num + 1])

    return longest


if __name__ == "__main__":
    findLHSNums = [1, 3, 2, 2, 5, 2, 3, 7]
    print(findLHSByCounter(nums=findLHSNums))
