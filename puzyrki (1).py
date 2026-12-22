import random
import time
from hashlib import algorithms_available
#1
random.seed(42)                      # фиксированный seed — данные одинаковые у всех
BASE = [random.randint(0, 9999) for _ in range(5000)]

DATA = {
    "A_random":       BASE,                                   # случайные
    "B_sorted":       sorted(BASE),                           # отсортированы по возрастанию
    "C_reverse":      sorted(BASE, reverse=True),             # отсортированы по убыванию
    "D_nearly":       None,                                   # почти отсортированные (см. ниже)
    "E_dups":         [random.randint(0, 49) for _ in range(5000)],  # всего 50 уникальных значений
}

# Набор D: отсортированный массив + 50 случайных перестановок соседних пар
D = sorted(BASE)
for _ in range(50):
    i = random.randint(0, len(D) - 2)
    D[i], D[i+1] = D[i+1], D[i]
DATA["D_nearly"] = D
arr = DATA["A_random"].copy()

#2

def buble_sort(arr):
    arr = arr.copy()
    n = len(arr)

    cmp_count = 0
    swap_count = 0

    for i in range(n):
        swapped = False

        for j in range(n - 1):
            cmp_count += 1

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j] #если условие истино, Python  меняет элементы местами
                swap_count +=1

    return arr, cmp_count, swap_count

#3

def buble_sort_early(arr):
    arr = arr.copy()
    n = len(arr)

    cmp_count = 0
    swap_count = 0

    for i in range(n):
        swapped = False

        for j in range(n - 1):
            cmp_count += 1

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]  # если условие истино, Python  меняет элементы местами
                swap_count += 1
                swapped = True

        if not swapped: break

    return arr, cmp_count, swap_count

#4
def buble_sort_last_swap(arr):
    arr = arr.copy()
    n = len(arr)

    cmp_count = 0
    swap_count = 0

    end = n - 1

    while end > 0:
        last_swap = 0

        for j in range(n - 1):
            cmp_count += 1

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]  # если условие истино, Python  меняет элементы местами
                swap_count += 1
                last_swap = j

        end = last_swap

    return arr, cmp_count, swap_count

#5
def cocktail_sort(arr):
    arr = arr.copy()
    n = len(arr)

    cmp_count = 0
    swap_count = 0

    left = 0
    right = n - 1

    while left < right:

        swapped = False

        for j in range(n - 1):
            cmp_count += 1

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]  # если условие истино, Python  меняет элементы местами
                swap_count += 1
                swapped = True

        right -= 1

        if not swapped: break

        swapped = False

        for j in range(right, left, -1):

            cmp_count += 1

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]  # если условие истино, Python  меняет элементы местами
                swap_count += 1
                swapped = True

        left += 1

        if not swapped: break

    return arr, cmp_count, swap_count

#7

algorithms = {"Basic": buble_sort, "Early Exit": buble_sort_early, "Last Swap": buble_sort_last_swap, "Cockatail": cocktail_sort}

print("BABLE SORT LAB")
print("=" * 100)

for data_name, data in DATA.items():

    print(f"\nDataset: {data_name}")
    print("=" * 100)

    for alg_name, alg_func in algorithms.items():

        arr = data.copy()

        start_time = time.perf_counter()

        result, cmp_count, swap_count = buble_sort(arr)

        end_time = time.perf_counter()

        elapsed = end_time - start_time

        correct = result == sorted(data)

        print(f"{alg_name:12} | " f"Correct: {correct} | " f"Comparisions: {cmp_count:10} | " f"Swaps: {swap_count:10} | " f"Time: {elapsed:.4f} sec." )
