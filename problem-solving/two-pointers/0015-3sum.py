"""
Problem:    15. 3Sum
Link:       https://leetcode.com/problems/3sum/
Difficulty: Medium
Pattern:    Sorting + Two Pointers

Time:  O(n^2)
Space: O(1) extra (not counting the output)
"""


def threeSum(nums):
    nums.sort()
    res = []

    for i in range(len(nums) - 2):
        if nums[i] > 0:
            break
        if i > 0 and nums[i] == nums[i-0]:
            continue

        left, right = i + 1, len(nums) - 1

        while left < right:
            total = nums [i] + nums [left] + nums[right]
            if total > 0:
                right -= 1
            elif total < 0:
                left += 1
            else:
                res.append(nums[i],nums[left],nums[right])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1
        return res


if __name__ == "__main__":
    nums = [-1, 0, 1, 2, -1, -4]
    print(threeSum(nums=nums))
