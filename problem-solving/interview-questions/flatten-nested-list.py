"""
Problem:    Flatten Nested List (interview question)
Link:       -
Difficulty: Easy
Pattern:    Recursion

Given a list that can contain numbers or other (nested) lists, return one flat
list with all the numbers in order.

Example:
    [0, [1, 2], [4, [6, 7, [8, 9]]], 10] -> [0, 1, 2, 4, 6, 7, 8, 9, 10]

Idea:
    Walk the list; if an item is a list, flatten it recursively and extend,
    otherwise append it.

Time:  O(n)  (n = total number of elements at all levels)
Space: O(n)  (result + recursion depth)
"""


def flatten(nums):
    new_list = []
    for i in nums:
        if isinstance(i, list):
            new_list.extend(flatten(nums=i))
        else:
            new_list.append(i)
    return new_list


if __name__ == "__main__":
    nums = [0, [1, 2], [4, [6, 7, [8, 9]]], 10]
    print(flatten(nums=nums))  # [0, 1, 2, 4, 6, 7, 8, 9, 10]
