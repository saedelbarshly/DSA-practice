"""
Problem:    268. Missing Number
Link:       https://leetcode.com/problems/missing-number/
Difficulty: Easy
Pattern:    Binary Search (also solvable with math / sorting)

Approaches:
    1. Math: expected_sum - actual_sum        -> O(n) time, O(1) space
    2. Sort then find first nums[i] != i      -> O(n log n)
    3. Binary search (array must be sorted)   -> O(log n) after sorting
"""


def missingNumber(nums):
    # n = len(nums)
    # expected_sum = n * (n + 1) // 2
    # actual_sum = sum(nums)
    # return expected_sum - actual_sum

    # nums.sort()
    # for i in range(len(nums)):
    #     if nums[i] != i:
    #         return i

    left, right = 0, len(nums)
    while left < right:
        mid = (left + right) // 2
        if nums[mid] == mid:
            left = mid + 1
        else:
            right = mid
    return left


if __name__ == "__main__":
    missingNumberArr = [0, 1]
    print(missingNumber(nums=missingNumberArr))
