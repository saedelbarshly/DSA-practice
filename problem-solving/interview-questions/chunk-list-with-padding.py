"""
Problem:    Chunk List With Padding (interview question)
Link:       -
Difficulty: Easy
Pattern:    Arrays

Given an iterable, a chunk size n, and a padding value `0`, write a function
that splits the iterable into sublists of size n.
Each sublist must contain exactly n elements.
If the iterable runs out of elements, pad the final chunk with the pad value.

Example:
    List: [1, 2, 3, 4, 5, 6, 7]  Chunk size: 3
    Expected result: [[1, 2, 3], [4, 5, 6], [7, 0, 0]]

Idea:
    Fill an inner list; when it reaches size k push it to the result and start
    a new one. At the end pad whatever is left with zeros.

Time:  O(n)
Space: O(n)
"""


def make_chunk(chunk, k):
    outer_list = []
    inner_list = []

    for i in chunk:
        inner_list.append(i)
        if len(inner_list) == k:
            outer_list.append(inner_list)
            inner_list = []

    if inner_list:
        inner_list.extend([0] * (k - len(inner_list)))
        outer_list.append(inner_list)
    return outer_list


if __name__ == "__main__":
    chunk = [1, 2, 3, 4, 5, 6, 7]
    print(make_chunk(chunk=chunk, k=3))  # [[1, 2, 3], [4, 5, 6], [7, 0, 0]]
