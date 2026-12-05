"""
Problem:    11. Container With Most Water
Link:       https://leetcode.com/problems/container-with-most-water/
Difficulty: Medium
Pattern:    Two Pointers

Time:  O(n)
Space: O(1)
"""


def maxArea(height):
    left, right, maxSpace = 0, len(height) - 1, 0

    while left < right:
        maxSpace = max(maxSpace, min(height[left], height[right]) * (right - left))
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return maxSpace


if __name__ == "__main__":
    height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    print(maxArea(height=height))
