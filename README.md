# DSA Practice

My daily practice in **Data Structures**, **Algorithms**, and **Problem Solving** (Python).

```
dsa-practice/
├── data-structures/     # building data structures from scratch (one file each)
├── algorithms/          # one file per algorithm family (searching, sorting, ...)
└── problem-solving/     # one file per problem, grouped by pattern
    ├── two-pointers/
    ├── hashing/
    ├── sliding-window/
    ├── binary-search/
    ├── arrays-and-strings/
    └── interview-questions/   # questions I got in real interviews
```

**Status:** ✅ solved · 🔧 needs fix · 🚧 in progress

---

## Data Structures

| Structure | File | Status |
|-----------|------|--------|
| Hash Table (open addressing, linear probing) | [hash_table.py](data-structures/hash_table.py) | 🚧 `delete` not done |

## Algorithms

| Algorithm | File | Time | Status |
|-----------|------|------|--------|
| Linear Search | [searching.py](algorithms/searching.py) | O(n) | ✅ |
| Binary Search | [searching.py](algorithms/searching.py) | O(log n) | ✅ |
| Bubble Sort | [sorting.py](algorithms/sorting.py) | O(n²) | ✅ |
| Selection Sort | [sorting.py](algorithms/sorting.py) | O(n²) | ✅ |
| Insertion Sort | [sorting.py](algorithms/sorting.py) | O(n²) | ✅ |

## Problem Solving

| # | Problem | Difficulty | Pattern | Solution | Status |
|---|---------|------------|---------|----------|--------|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Hash Map | [py](problem-solving/hashing/0001-two-sum.py) | 🔧 |
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | Sliding Window | [py](problem-solving/sliding-window/0003-longest-substring-without-repeating-characters.py) | ✅ |
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | Two Pointers | [py](problem-solving/two-pointers/0011-container-with-most-water.py) | ✅ |
| 12 | [Integer to Roman](https://leetcode.com/problems/integer-to-roman/) | Medium | Hash Map / Greedy | [py](problem-solving/hashing/0012-integer-to-roman.py) | 🚧 |
| 13 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer/) | Easy | Hash Map | [py](problem-solving/hashing/0013-roman-to-integer.py) | ✅ |
| 15 | [3Sum](https://leetcode.com/problems/3sum/) | Medium | Two Pointers | [py](problem-solving/two-pointers/0015-3sum.py) | 🔧 |
| 80 | [Remove Duplicates from Sorted Array II](https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/) | Medium | Two Pointers | [py](problem-solving/two-pointers/0080-remove-duplicates-from-sorted-array-ii.py) | ✅ |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Two Pointers | [py](problem-solving/two-pointers/0125-valid-palindrome.py) | ✅ |
| 205 | [Isomorphic Strings](https://leetcode.com/problems/isomorphic-strings/) | Easy | Hash Map | [py](problem-solving/hashing/0205-isomorphic-strings.py) | ✅ |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Hash Map | [py](problem-solving/hashing/0217-contains-duplicate.py) | ✅ |
| 219 | [Contains Duplicate II](https://leetcode.com/problems/contains-duplicate-ii/) | Easy | Hash Map | [py](problem-solving/hashing/0219-contains-duplicate-ii.py) | ✅ |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | Hash Map | [py](problem-solving/hashing/0242-valid-anagram.py) | ✅ |
| 268 | [Missing Number](https://leetcode.com/problems/missing-number/) | Easy | Binary Search | [py](problem-solving/binary-search/0268-missing-number.py) | ✅ |
| 392 | [Is Subsequence](https://leetcode.com/problems/is-subsequence/) | Easy | Two Pointers | [py](problem-solving/two-pointers/0392-is-subsequence.py) | 🔧 |
| 594 | [Longest Harmonious Subsequence](https://leetcode.com/problems/longest-harmonious-subsequence/) | Easy | Hash Map | [py](problem-solving/hashing/0594-longest-harmonious-subsequence.py) | ✅ |
| 643 | [Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) | Easy | Sliding Window | [py](problem-solving/sliding-window/0643-maximum-average-subarray-i.py) | ✅ |
| - | Alphabetic Palindrome | Easy | Two Pointers | [py](problem-solving/two-pointers/alphabetic-palindrome.py) | ✅ |
| - | Count Affordable Pairs | Medium | Two Pointers | [py](problem-solving/two-pointers/count-affordable-pairs.py) | ✅ |
| - | Search Suggestions | Medium | Sorting + Prefix | [py](problem-solving/arrays-and-strings/search-suggestions.py) | 🔧 |
| - | Bigger Than Previous Average | Easy | Prefix Sum | [py](problem-solving/arrays-and-strings/bigger-than-previous-average.py) | ✅ |

## Interview Questions

Questions I was asked in real interviews.

| Problem | Difficulty | Pattern | Solution | Status |
|---------|------------|---------|----------|--------|
| Chunk List With Padding | Easy | Arrays | [py](problem-solving/interview-questions/chunk-list-with-padding.py) | ✅ |
| Flatten Nested List | Easy | Recursion | [py](problem-solving/interview-questions/flatten-nested-list.py) | ✅ |
| Move Zeroes To The End | Easy | Two Pointers | [py](problem-solving/interview-questions/move-zeroes.py) | ✅ |

---

### How I add a new problem
1. Copy [`problem-solving/_template.py`](problem-solving/_template.py) into the right pattern folder.
2. Name it `<leetcode-number>-<problem-slug>.py` (e.g. `0001-two-sum.py`).
3. Add a row to the table above.
4. Commit: `solve: 0001 two sum (easy, hash map)`.
