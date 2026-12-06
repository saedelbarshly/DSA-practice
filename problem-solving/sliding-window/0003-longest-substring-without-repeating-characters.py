"""
Problem:    3. Longest Substring Without Repeating Characters
Link:       https://leetcode.com/problems/longest-substring-without-repeating-characters/
Difficulty: Medium
Pattern:    Sliding Window (variable size) + Hash Set / Hash Map

Idea 1 (shrink step by step, set):
    Grow the window with `right`. If the new char is already in the window,
    shrink from `left` (removing chars from the set) until it isn't.
    Track the biggest window size seen.

Idea 2 (jump left, map of last index):
    Remember the last index of every char. When the new char was last seen
    inside the window (last_seen[char] >= left), jump `left` straight to
    last_seen[char] + 1 instead of moving it one step at a time.

Time:  O(n)  - both: idea 1 moves each pointer at most n times, idea 2 has one pass
Space: O(k)  - k = number of distinct chars
"""


def lengthOfLongestSubstring(s: str) -> int:
    """Idea 1: shrink the window one char at a time."""
    left = 0
    longest = 0
    seen = set()
    for right_idx, char in enumerate(s):
        while char in seen:
            seen.remove(s[left])
            left += 1
        seen.add(char)
        longest = max(longest, right_idx - left + 1)
    return longest


def lengthOfLongestSubstringJump(s: str) -> int:
    """Idea 2: jump `left` past the previous copy of the char."""
    left = 0
    longest = 0
    last_seen = {}
    for right_idx, char in enumerate(s):
        # only jump if the previous copy is inside the current window
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right_idx
        longest = max(longest, right_idx - left + 1)
    return longest


if __name__ == "__main__":
    tests = [
        ("abcabcbb", 3),  # "abc"
        ("bbbbb", 1),     # "b"
        ("pwwkew", 3),    # "wke"
        ("", 0),
        ("abba", 2),      # checks the `>= left` guard in idea 2
    ]
    for s, expected in tests:
        print(
            repr(s),
            lengthOfLongestSubstring(s),
            lengthOfLongestSubstringJump(s),
            "expected", expected,
        )
