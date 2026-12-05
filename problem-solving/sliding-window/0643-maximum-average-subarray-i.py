"""
Problem:    643. Maximum Average Subarray I
Link:       https://leetcode.com/problems/maximum-average-subarray-i/
Difficulty: Easy
Pattern:    Sliding Window (fixed size)

Time:  O(n)
Space: O(1)
"""


def findMaxAverage(nums, k):
    max_sum = sum(nums[:k])
    current_sum = max_sum

    for i in range(k, len(nums)):
        current_sum += nums[i] - nums[i - k]
        max_sum = max(max_sum, current_sum)

    return max_sum / k


if __name__ == "__main__":
    findMaxAverageNums = [1, 12, -5, -6, 50, 3]
    k = 4
    print(findMaxAverage(nums=findMaxAverageNums, k=k))
