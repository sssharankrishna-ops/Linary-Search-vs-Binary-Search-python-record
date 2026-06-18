import matplotlib.pyplot as plt
import math


sizes = [10, 100, 1000, 10000, 100000, 1000000]


linear_comparisons = sizes
binary_comparisons = [math.ceil(math.log2(n)) for n in sizes]


improvement = [round(l / b, 1) for l, b in zip(linear_comparisons, binary_comparisons)]


print("\nComparison Table")
print("-" * 60)
print(f"{'Array Size':<15}{'Linear':<15}{'Binary':<15}{'Improvement'}")
print("-" * 60)

for n, l, b, imp in zip(sizes, linear_comparisons, binary_comparisons, improvement):
    print(f"{n:<15}{l:<15}{b:<15}{imp}x")


plt.figure(figsize=(10, 6))

plt.plot(
    sizes,
    linear_comparisons,
    marker='o',
    linewidth=2,
    label='Linear Search O(n)'
)

plt.plot(
    sizes,
    binary_comparisons,
    marker='s',
    linewidth=2,
    label='Binary Search O(log n)'
)

plt.xscale('log')  
plt.yscale('log')

plt.title("Linear Search vs Binary Search")
plt.xlabel("Input Size (n)")
plt.ylabel("Number of Comparisons")
plt.grid(True, which="both", linestyle="--")
plt.legend()


plt.annotate(
    f"{improvement[-1]}x Faster",
    (sizes[-1], binary_comparisons[-1]),
    xytext=(sizes[-2], binary_comparisons[-1] * 5),
    arrowprops=dict()
)

plt.show()
