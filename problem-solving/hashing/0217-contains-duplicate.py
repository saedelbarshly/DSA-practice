"""
Problem:    217. Contains Duplicate
Link:       https://leetcode.com/problems/contains-duplicate/
Difficulty: Easy
Pattern:    Hash Map

Time:  O(n)
Space: O(n)
"""


def containsDuplicate(nums):
    seen = {}
    for num in nums:
        if num in seen:
            return True
        else:
            seen[num] = 1
    return False


if __name__ == "__main__":
    containsDuplicateNums = [1, 2, 3]
    print(containsDuplicate(nums=containsDuplicateNums))
