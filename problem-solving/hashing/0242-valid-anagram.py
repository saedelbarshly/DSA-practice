"""
Problem:    242. Valid Anagram
Link:       https://leetcode.com/problems/valid-anagram/
Difficulty: Easy
Pattern:    Hash Map (frequency count)

Time:  O(n)
Space: O(1) (at most 26 letters)
"""


def isAnagram(s, t):
    if len(s) != len(t):
        return False

    catlog = {}
    for ch in s:
        if ch in catlog:
            catlog[ch] = catlog[ch] + 1
        else:
            catlog[ch] = 1

    for ch in t:
        if ch not in catlog:
            return False

        if catlog[ch] == 1:
            del catlog[ch]
        else:
            catlog[ch] = catlog[ch] - 1

    return bool(not catlog)


if __name__ == "__main__":
    isAnagramS = "aab"
    isAnagramT = "aaa"
    print(isAnagram(s=isAnagramS, t=isAnagramT))
