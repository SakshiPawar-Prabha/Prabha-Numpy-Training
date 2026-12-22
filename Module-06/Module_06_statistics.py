import numpy as np

print("NumPy Version:", np.__version__)

# 1. Reduction Operations
print("\n1. Reduction Operations")

arr = np.array([10, 20, 30, 40, 50])

print("Array:", arr)
print("Sum:", np.sum(arr))
print("Product:", np.prod(arr))
print("Minimum:", np.min(arr))
print("Maximum:", np.max(arr))
print("Index of Minimum:", np.argmin(arr))
print("Index of Maximum:", np.argmax(arr))


# 2. Central Tendency
print("\n2. Central Tendency")

marks = np.array([60, 70, 80, 90, 100])

print("Marks:", marks)
print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Average:", np.average(marks))

weights = np.array([1, 2, 3, 2, 1])
print("Weighted Average:", np.average(marks, weights=weights))


# 3. Dispersion
print("\n3. Dispersion")

data = np.array([10, 20, 30, 40, 50])

print("Data:", data)
print("Standard Deviation:", np.std(data))
print("Variance:", np.var(data))
print("Range:", np.ptp(data))
print("25th Percentile:", np.percentile(data, 25))
print("50th Percentile:", np.percentile(data, 50))
print("Quantile:", np.quantile(data, 0.75))


# 4. Axis-wise Aggregation
print("\n4. Axis-wise Aggregation")

matrix = np.array([[10, 20, 30], [40, 50, 60]])

print("Matrix:\n", matrix)
print("Sum Axis 0 (Column-wise):", np.sum(matrix, axis=0))
print("Sum Axis 1 (Row-wise):", np.sum(matrix, axis=1))
print("Mean Axis 0:", np.mean(matrix, axis=0))
print("Mean Axis 1:", np.mean(matrix, axis=1))
print("Sum with Keepdims:\n", np.sum(matrix, axis=0, keepdims=True))


# 5. Cumulative Operations
print("\n5. Cumulative Operations")

numbers = np.array([1, 2, 3, 4, 5])

print("Numbers:", numbers)
print("Cumulative Sum:", np.cumsum(numbers))
print("Cumulative Product:", np.cumprod(numbers))
print("Difference:", np.diff(numbers))

print("\nModule 06 Completed Successfully!")