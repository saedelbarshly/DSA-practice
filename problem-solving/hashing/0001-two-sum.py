"""
Problem:    1. Two Sum
Link:       https://leetcode.com/problems/two-sum/
Difficulty: Easy
Pattern:    Hash Map

Time:  O(n)
Space: O(n)
"""


def twoSum(nums, target):
    # brute force: O(n^2)
    # for i in range(len(nums)):
    #     for j in range(i + 1, len(nums)):
    #         if nums[i] + nums[j] == target:
    #             return [i, j]
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i


if __name__ == "__main__":
    tnums = [3, 2, 4]
    ttarget = 6
    print(twoSum(nums=tnums, target=ttarget))
