"""
Problem:    Move Zeroes To The End (interview question)
Link:       -
Difficulty: Easy
Pattern:    Two Pointers

Move all zeros to the end of the list, keeping the order of the non-zero
elements.

Example:
    [1, 7, 0, 0, 8, 0, 10, 12, 0, 4] -> [1, 7, 8, 10, 12, 4, 0, 0, 0, 0]

Solution 1 (pop + append):
    Pop every zero and append it to the end. Go backwards, so popping
    doesn't shift the items we still have to check (going forwards skips
    the item right after a popped zero, e.g. [0, 0, 1] stays wrong).
    Time: O(n^2) (pop is O(n))   Space: O(1)

Solution 2 (two pointers):
    `pos` marks where the next non-zero goes; swap every non-zero into it.
    Time: O(n)   Space: O(1)
"""


def move_zero(nums):
    for idx in range(len(nums) - 1, -1, -1):
        if nums[idx] == 0:
            nums.append(nums.pop(idx))
    return nums


def move_zero_two_pointer(nums):
    pos = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[pos], nums[i] = nums[i], nums[pos]
            pos += 1
    return nums


if __name__ == "__main__":
    unlisted = [1, 7, 0, 0, 8, 0, 10, 12, 0, 4]
    print(move_zero(unlisted.copy()))              # [1, 7, 8, 10, 12, 4, 0, 0, 0, 0]
    print(move_zero_two_pointer(unlisted.copy()))  # [1, 7, 8, 10, 12, 4, 0, 0, 0, 0]
