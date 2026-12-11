"""
Problem:    80. Remove Duplicates from Sorted Array II
Link:       https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/
Difficulty: Medium
Pattern:    Two Pointers (read / write)

Time:  O(n)
Space: O(1)
"""


def removeDuplicates(numbers):

    # w, r = 2, 2
    # while r < len(numbers):
    #     if numbers[r] == numbers[w - 2]:
    #         r += 1
    #     else:
    #         numbers[w] = numbers[r]
    #         r += 1
    #         w += 1
    # return w

    write = 2
    for i in range(2, len(numbers)):

        if numbers[i] == numbers[write - 2]:
            continue
        else:
            # numbers[write] = numbers[i]
            write += 1

    return write


if __name__ == "__main__":
    numbers = [0, 0, 1, 1, 1, 1, 2, 3, 3]
    print(removeDuplicates(numbers=numbers))
