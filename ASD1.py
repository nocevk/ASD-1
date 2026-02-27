import timeit
import random
from tabulate import tabulate

def measure_time(func, *args):
    """Універсальна функція для заміру часу виконання алгоритмів"""
    start_time = timeit.default_timer()
    result = func(*args)
    end_time = timeit.default_timer()
    exec_time = end_time - start_time
    return result, exec_time

# ==========================================
# 1. АЛГОРИТМИ ПОШУКУ
# ==========================================

def linear_search(arr, target):
    """Лінійний пошук (Алгоритм А) - прохід по всіх елементах"""
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

def binary_search(arr, target):
    """Бінарний пошук (Алгоритм В) - тільки для відсортованих масивів"""
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = (low + high) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

# ==========================================
# 2. АЛГОРИТМИ СОРТУВАННЯ
# ==========================================

def bubble_sort(arr):
    """Сортування бульбашкою (Алгоритм А)"""
    n = len(arr)
    arr_copy = arr[:]
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr_copy[j] > arr_copy[j + 1]:
                arr_copy[j], arr_copy[j + 1] = arr_copy[j + 1], arr_copy[j]
                swapped = True
        if not swapped:
            break
    return arr_copy

def shell_sort(arr):
    """Сортування Шелла (Алгоритм F)"""
    n = len(arr)
    arr_copy = arr[:]
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = arr_copy[i]
            j = i
            while j >= gap and arr_copy[j - gap] > temp:
                arr_copy[j] = arr_copy[j - gap]
                j -= gap
            arr_copy[j] = temp
        gap //= 2
    return arr_copy

# Інші алгоритми для порівняльної таблиці
def insertion_sort(lst):
    arr = lst[:]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def selection_sort(arr_in):
    arr = arr_in[:]
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# ==========================================
# 3. ЛОГІКА ВАРІАНТУ 7
# ==========================================

def find_duplicates_var7(arr_a, arr_b):
    """
    Варіант 7: Знайти дублікати або тільки в А, або тільки в В.
    Використовує Linear Search для A та Binary Search для B.
    """
    # Пошук дублікатів в А (Linear Search)
    duplicates_a = set()
    for i in range(len(arr_a)):
        target = arr_a[i]
        if linear_search(arr_a[i+1:], target) != -1:
            duplicates_a.add(target)

    # Пошук дублікатів в В (Shell Sort + Binary Search)
    sorted_b = shell_sort(arr_b)
    duplicates_b = set()
    for i in range(len(sorted_b)):
        target = sorted_b[i]
        # Перевірка сусідніх елементів у відсортованому масиві
        if (i > 0 and sorted_b[i-1] == target) or (i < len(sorted_b)-1 and sorted_b[i+1] == target):
            duplicates_b.add(target)

    combined = list(duplicates_a.union(duplicates_b))
    return bubble_sort(combined)

# ==========================================
# 4. ГЕНЕРАЦІЯ ДАНИХ ТА ТЕСТУВАННЯ
# ==========================================

# Підготовка тестових наборів
data_sizes = {
    "Smallest": 10,
    "Small": 100,
    "Big": 1000,
    "Largest": 10000
}

test_arrays = [
    ("Random Smallest", [random.randint(0, 1000) for _ in range(10)]),
    ("Random Small", [random.randint(0, 1000) for _ in range(100)]),
    ("Random Big", [random.randint(0, 1000) for _ in range(1000)]),
    ("Random Largest", [random.randint(0, 10000) for _ in range(10000)]),
]

# Додаткові варіації для Largest
largest_data = [random.randint(0, 10000) for _ in range(10000)]
test_arrays.append(("Almost Sorted", sorted(largest_data)[:9000] + sorted(largest_data, reverse=True)[9000:]))
test_arrays.append(("Reversed", sorted(largest_data, reverse=True)))

# --- ВИВІД РЕЗУЛЬТАТІВ БЕНЧМАРКІНГУ ---

print("\n - ASD1.py:151" + "=" * 60)
print("РЕЗУЛЬТАТИ СОРТУВАННЯ (ЧАС В СЕКУНДАХ) - ASD1.py:152")
print("= - ASD1.py:153" * 60)

sorting_functions = [
    ("Insertion Sort", insertion_sort),
    ("Bubble Sort", bubble_sort),
    ("Shell Sort", shell_sort),
    ("Selection Sort", selection_sort),
    ("Built-in Sorted", sorted)
]

sort_table = []
headers_sort = ["Sorting Algorithm"] + [name for name, _ in test_arrays]

for sort_name, sort_func in sorting_functions:
    row = [sort_name]
    for _, data in test_arrays:
        _, exec_time = measure_time(sort_func, data)
        row.append(f"{exec_time:.6f}")
    sort_table.append(row)

print(tabulate(sort_table, headers=headers_sort, tablefmt="github - ASD1.py:173"))

# --- ВИКОНАННЯ ОСНОВНОГО ЗАВДАННЯ ---

print("\n - ASD1.py:177" + "=" * 60)
print("ВИКОНАННЯ ЗАВДАННЯ ВАРІАНТУ 7 - ASD1.py:178")
print("= - ASD1.py:179" * 60)

A_lab = [random.randint(1, 20) for _ in range(30)]
B_lab = [random.randint(1, 20) for _ in range(30)]

print(f"Масив A: {A_lab} - ASD1.py:184")
print(f"Масив B: {B_lab} - ASD1.py:185")

result_duplicates = find_duplicates_var7(A_lab, B_lab)
print(f"\nЗнайдені дублікати (відсортовано): {result_duplicates} - ASD1.py:188")