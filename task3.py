import numpy as np
import pandas as pd
import timeit
from random import randint

def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i-1
        while j >=0 and key < lst[j] :
                lst[j+1] = lst[j]
                j -= 1
        lst[j+1] = key 
    return lst


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]
    return merge(merge_sort(left_half), merge_sort(right_half))

def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0

    # Спочатку об'єднайте менші елементи
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    # Якщо в лівій або правій половині залишилися елементи, додайте їх до результату
    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1

    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1

    return merged


def generate_data():
    def rand_ex(n):
        return [randint(1, n) for _ in range(n)]
    def half_ex(n):
        res = [x for x in range(n//2 + 1, n + 1)]
        res.extend(rand_ex(n//2))
        return res
    def hard_ex(n):
        return [x for x in range(n, 0, -1)]

    sizes = [100, 1000, 10000]
    gen_sample = [half_ex, rand_ex, hard_ex]
    data = [[], [], []]
    for i in range(3):
        for j in range(3):
            data[i].append(gen_sample[i](sizes[j]))
    return data
    

def measure_sort_time_O(samples, sort_method):
    res = np.zeros((3, 3), dtype=float)
    for ind, _ in np.ndenumerate(res):
        i, j = ind
        def ssort():
            return sort_method(samples[i][j])
        res[i][j] = timeit.timeit(ssort, number=100)
    return res


if __name__ == "__main__":
    samples_arr = generate_data()
    insert_metrics = measure_sort_time_O(samples_arr, insertion_sort)
    merge_metrics = measure_sort_time_O(samples_arr, merge_sort)
    timsort_metrics = measure_sort_time_O(samples_arr, sorted)

    rows_headers = ["частково сорт.", "випадкові", "найважчий випадок"]
    cols_headers = ["100 ел.", "1000 ел.", "10000 ел."]
    insert_df = pd.DataFrame(insert_metrics, index=rows_headers, columns=cols_headers)
    merge_df = pd.DataFrame(merge_metrics, index=rows_headers, columns=cols_headers)
    tim_df = pd.DataFrame(timsort_metrics, index=rows_headers, columns=cols_headers)
    print("\nТаблиця середнього часу сортування методом вставки")
    print(insert_df)
    print("\nТаблиця середнього часу сортування методом злиття")
    print(merge_df)
    print("\nТаблиця середнього часу сортування методом Timsort")
    print(tim_df)