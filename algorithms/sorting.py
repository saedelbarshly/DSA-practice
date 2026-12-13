# sorting algorithms
# all three: time O(n^2), space O(1) (in place)


# bubble sort
# after every pass the biggest remaining element bubbles to the end,
# so the last i elements are already sorted
def bubble_sort(lst):
    n = len(lst)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if lst[j + 1] < lst[j]:
                lst[j + 1], lst[j] = lst[j], lst[j + 1]
                swapped = True
        if not swapped:  # no swaps -> already sorted (best case O(n))
            break
    return lst


# selection sort
# every pass picks the smallest remaining element and puts it at the front
def selection_sort(lst):
    n = len(lst)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if lst[j] < lst[min_idx]:
                min_idx = j

        if min_idx != i:
            lst[i], lst[min_idx] = lst[min_idx], lst[i]

    return lst


# insertion sort
# take each element (key) and shift the bigger ones to the right
# until the key finds its place in the sorted left part
def insertion_sort(lst):
    n = len(lst)
    for i in range(1, n):
        key = lst[i]
        j = i - 1

        # check j >= 0 first, otherwise lst[-1] gets compared
        while j >= 0 and key < lst[j]:
            lst[j + 1] = lst[j]
            j -= 1

        lst[j + 1] = key

    return lst


if __name__ == "__main__":
    lst = [12, 5, 8, 3, 15, 1]
    # pass a copy to each one, they sort in place
    print(bubble_sort(lst.copy()))
    print(selection_sort(lst.copy()))
    print(insertion_sort(lst.copy()))
