"""
Problem:    205. Isomorphic Strings
Link:       https://leetcode.com/problems/isomorphic-strings/
Difficulty: Easy
Pattern:    Hash Map + Set

Time:  O(n)
Space: O(n)
"""


def isIsomorphic(s, t):
    table = {}
    used = set()
    for i, ch in enumerate(s):
        if ch in table:
            if table[ch] != t[i]:
                return False
        else:
            if t[i] in used:
                return False

            table[ch] = t[i]
            used.add(t[i])
    return True


if __name__ == "__main__":
    isIsomorphicS = "ab"
    isIsomorphicT = "aa"
    print(isIsomorphic(s=isIsomorphicS, t=isIsomorphicT))
