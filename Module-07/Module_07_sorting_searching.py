import numpy as np

print("NumPy Version:", np.__version__)

# 1. Sorting
print("\n1. Sorting")

arr = np.array([50, 20, 40, 10, 30])

print("Original:", arr)
print("Sorted:", np.sort(arr))
print("Argsort:", np.argsort(arr))

matrix = np.array([[30, 10, 20], [60, 40, 50]])

print("Original Matrix:\n", matrix)
print("Sort Axis 0:\n", np.sort(matrix, axis=0))
print("Sort Axis 1:\n", np.sort(matrix, axis=1))


# 2. Partition and Top-K Selection
print("\n2. Partition and Top-K Selection")

numbers = np.array([90, 20, 70, 10, 50, 80, 30])

print("Original:", numbers)
print("Partition:", np.partition(numbers, 3))
print("Argpartition:", np.argpartition(numbers, 3))

top_k = np.sort(numbers)[-3:][::-1]
print("Top 3 Values:", top_k)


# 3. Searching
print("\n3. Searching")

values = np.array([10, 20, 30, 40, 50])

print("Original:", values)
print("Where:", np.where(values > 25))
print("Nonzero:", np.nonzero(values % 20 == 0))

sorted_values = np.array([10, 20, 30, 40, 50])
print("Searchsorted Position:", np.searchsorted(sorted_values, 35))


# 4. Unique Values
print("\n4. Unique Values")

data = np.array([10, 20, 10, 30, 20, 40, 30])

unique_values, counts = np.unique(data, return_counts=True)
unique_inverse = np.unique(data, return_inverse=True)[1]

print("Original:", data)
print("Unique Values:", unique_values)
print("Counts:", counts)
print("Inverse Indices:", unique_inverse)


# 5. Set Operations
print("\n5. Set Operations")

a = np.array([1, 2, 3, 4])
b = np.array([3, 4, 5, 6])

print("Array A:", a)
print("Array B:", b)
print("Union:", np.union1d(a, b))
print("Intersection:", np.intersect1d(a, b))
print("Difference:", np.setdiff1d(a, b))
print("Set XOR:", np.setxor1d(a, b))

print("\nModule 07 Completed Successfully!")