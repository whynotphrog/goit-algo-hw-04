import random
import timeit


def insertion_sort(arr):
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def timsort(arr):
    return sorted(arr)


def generate_data(size):
    return [random.randint(0, 100000) for _ in range(size)]


def benchmark():
    sizes = [100, 1000, 5000]

    for size in sizes:
        data = generate_data(size)

        print(f"\nArray size: {size}")

        t1 = timeit.timeit(lambda: insertion_sort(data), number=1)
        t2 = timeit.timeit(lambda: merge_sort(data), number=1)
        t3 = timeit.timeit(lambda: timsort(data), number=1)

        print(f"Insertion sort: {t1:.6f} sec")
        print(f"Merge sort:     {t2:.6f} sec")
        print(f"Timsort:        {t3:.6f} sec")


def merge_k_lists(lists):
    result = []
    for lst in lists:
        result = merge(result, lst)
    return result


if __name__ == "__main__":
    benchmark()

    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    print("\nMerged:", merge_k_lists(lists))