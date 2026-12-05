"""
Problem:    219. Contains Duplicate II
Link:       https://leetcode.com/problems/contains-duplicate-ii/
Difficulty: Easy
Pattern:    Hash Map (last seen index)

Time:  O(n)
Space: O(n)
"""


def containsNearbyDuplicate(nums, k):
    seen = {}
    for i, num in enumerate(nums):
        if num in seen and abs(seen[num] - i) <= k:
            return True
        seen[num] = i
    return False


if __name__ == "__main__":
    containsNearbyDuplicateNums = [1, 0, 1, 1]
    containsNearbyDuplicateK = 3
    print(containsNearbyDuplicate(nums=containsNearbyDuplicateNums, k=containsNearbyDuplicateK))
