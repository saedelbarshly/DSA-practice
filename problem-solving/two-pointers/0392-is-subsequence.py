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
    print(pointerS)


if __name__ == "__main__":
    s = "abc"
    t = "ahbgdc"
    print(isSubsequence(s=s, t=t))
