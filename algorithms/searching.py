# linear search algorithm

def linear_search(arr, target):
    for index in range(len(arr)):
        if arr[index] == target:
            return index
    return None

# time complexity: O(n)
# space complexity: O(1)

arr=[1, 2, 3, 4, 5]
# print(linear_search(arr, 9))  # Output: Index of target: 3


#binary search algorithm

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if target == arr[mid]:
            return mid
        elif target > arr[mid]:
            left = mid + 1
        else:
            right = mid - 1

    return None


# time complexity: O(log n)
# space complexity: O(1)
binary_arr = [1, 2, 3, 4, 5]
print(binary_search(binary_arr,5))  # Output: Index of target: 4