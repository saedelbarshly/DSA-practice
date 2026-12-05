"""
Problem:    Alphabetic Palindrome
Link:       -
Difficulty: Easy
Pattern:    Two Pointers

Time:  O(n)
Space: O(n) for the lowercased copy
"""


def isAlphabeticPalindrome(code):
    code = code.lower()
    l = 0
    r = len(code) - 1

    while r > l:
        if code[l] != code[r]:
            return False
        l += 1
        r -= 1
    return True


if __name__ == "__main__":
    code = "abc123cba"
    print(isAlphabeticPalindrome(code=code))
