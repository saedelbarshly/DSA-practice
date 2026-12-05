"""
Problem:    125. Valid Palindrome
Link:       https://leetcode.com/problems/valid-palindrome/
Difficulty: Easy
Pattern:    Two Pointers

Time:  O(n)
Space: O(n) for the cleaned string
"""


def isPalindrome(s):
    s = "".join(ch for ch in s if ch.isalnum()).lower()
    left = 0
    right = len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False

        left += 1
        right -= 1
    return True


if __name__ == "__main__":
    s = "race a car"
    print(isPalindrome(s=s))
