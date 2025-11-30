import random
import timeit


# Insertion Sort
def insertion_sort(arr):
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


# Merge Sort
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
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# Timsort (вбудований sorted)
def timsort(arr):
    return sorted(arr)


# Тестування

sizes = [100, 500, 1000]
results = []

for n in sizes:
    data = [random.randint(0, 10000) for _ in range(n)]

    t_insertion = timeit.timeit(lambda: insertion_sort(data), number=1)
    t_merge = timeit.timeit(lambda: merge_sort(data), number=1)
    t_tim = timeit.timeit(lambda: timsort(data), number=1)

    results.append((n, t_insertion, t_merge, t_tim))

# Вивід

print(f"{'Size':>6} | {'Insertion':>10} | {'Merge':>10} | {'Timsort':>10}")
print("-" * 45)
for n, t_insertion, t_merge, t_tim in results:
    print(f"{n:6} | {t_insertion:10.6f} | {t_merge:10.6f} | {t_tim:10.6f}")
