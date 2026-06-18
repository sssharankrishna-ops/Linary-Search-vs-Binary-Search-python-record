import matplotlib.pyplot as plt
import random
import time

sizes = [1000, 5000, 10000, 50000, 100000]

linear_times = []
binary_times = []

for size in sizes:
    arr = list(range(size))
    target = size - 1
    start = time.perf_counter()

    for i in arr:
        if i == target:
            break

    linear_times.append(time.perf_counter() - start)
    start = time.perf_counter()
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            break
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    binary_times.append(time.perf_counter() - start)
plt.figure(figsize=(10,6))
plt.plot(sizes, linear_times, marker='o', label='Linear Search')
plt.plot(sizes, binary_times, marker='s', label='Binary Search')

plt.title("Actual Runtime Comparison")
plt.xlabel("Array Size")
plt.ylabel("Execution Time (seconds)")
plt.legend()
plt.grid(True)

plt.show()
