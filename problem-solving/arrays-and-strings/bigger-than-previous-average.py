"""
Problem:    Element bigger than the average of all elements before it
Link:       -
Difficulty: Easy
Pattern:    Prefix sum

Time:  O(n^2) as written (sum() on every step) -> can be O(n) with a running sum
Space: O(1)
"""


def getBigEle(arr):
    ele = 0
    itetrator = 1
    for i in arr[1:]:
        res = sum(arr[:itetrator]) / len(arr[:itetrator])
        if i > res:
            ele = i

        itetrator += 1

    return ele


if __name__ == "__main__":
    arr = [100, 200, 150, 300]
    print(getBigEle(arr=arr))
