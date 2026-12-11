"""
Problem:    392. Is Subsequence
Link:       https://leetcode.com/problems/is-subsequence/
Difficulty: Easy
Pattern:    Two Pointers

Time:  O(n)
Space: O(1)
"""


def isSubsequence(s, t):
    pointerS = 0
    for i in range(len(t)):
        if pointerS < len(s) and s[pointerS] == t[i]:
            pointerS += 1
    return pointerS == len(s)


if __name__ == "__main__":
    tests = [
        ("abc", "ahbgdc", True),
        ("axc", "ahbgdc", False),
        ("", "ahbgdc", True),   # empty s is always a subsequence
        ("abc", "", False),
        ("aaa", "aa", False),
    ]
    for s, t, expected in tests:
        print(repr(s), repr(t), isSubsequence(s=s, t=t), "expected", expected)
