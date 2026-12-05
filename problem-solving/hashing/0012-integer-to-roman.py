"""
Problem:    12. Integer to Roman
Link:       https://leetcode.com/problems/integer-to-roman/
Difficulty: Medium
Pattern:    Hash Map / Greedy

Status: in progress
"""


def intToRoman(num):
    for i in reversed(num):
        return i


if __name__ == "__main__":
    roman_num = 3749
    print(intToRoman(roman_num))
