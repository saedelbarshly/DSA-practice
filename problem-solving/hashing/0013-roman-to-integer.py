"""
Problem:    13. Roman to Integer
Link:       https://leetcode.com/problems/roman-to-integer/
Difficulty: Easy
Pattern:    Hash Map

Idea:
    Walk from right to left; if a symbol is smaller than the one after it, subtract it.

Time:  O(n)
Space: O(1)
"""


def romanToInt(s):
    roman_sympole = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000,
    }
    num = 0
    last_value = 0
    for i in reversed(s):
        value = roman_sympole[i]
        if value < last_value:
            num -= value
        else:
            num += value
        last_value = value
    return num


if __name__ == "__main__":
    s = "XXIV"
    print(romanToInt(s=s))
