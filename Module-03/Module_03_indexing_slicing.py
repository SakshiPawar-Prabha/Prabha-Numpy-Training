import numpy as np

print("NumPy Version:", np.__version__)

# 1. Basic Indexing
print("\n1. Basic Indexing")

arr = np.array([10, 20, 30, 40, 50])

print("Original Array:", arr)
print("Positive Index 0:", arr[0])
print("Positive Index 2:", arr[2])
print("Negative Index -1:", arr[-1])
print("Negative Index -2:", arr[-2])

matrix = np.array([[10, 20, 30], [40, 50, 60]])

print("2D Array:\n", matrix)
print("Element at [0, 1]:", matrix[0, 1])
print("Element at [1, 2]:", matrix[1, 2])


# 2. Array Slicing
print("\n2. Array Slicing")

numbers = np.array([10, 20, 30, 40, 50, 60])

print("Original:", numbers)
print("First Three:", numbers[:3])
print("From Index 2:", numbers[2:])
print("Index 1 to 4:", numbers[1:5])
print("Step 2:", numbers[::2])
print("Reverse:", numbers[::-1])

print("First Row:", matrix[0, :])
print("Second Column:", matrix[:, 1])
print("Selected Rows and Columns:\n", matrix[:, 1:3])


# 3. Boolean Indexing
print("\n3. Boolean Indexing")

values = np.array([10, 25, 30, 45, 50, 65])

mask = values > 30

print("Original:", values)
print("Boolean Mask:", mask)
print("Values Greater Than 30:", values[mask])
print("Even Values:", values[values % 2 == 0])

condition = (values > 20) & (values < 60)
print("Values Between 20 and 60:", values[condition])


# 4. Advanced Indexing
print("\n4. Advanced Indexing")

data = np.array([10, 20, 30, 40, 50])

indices = np.array([0, 2, 4])

print("Original:", data)
print("Integer Array Indexing:", data[indices])
print("Where Condition:", np.where(data > 25))
print("Where Result:", np.where(data > 25, data, 0))


# 5. Selection and Assignment
print("\n5. Selection and Assignment")

marks = np.array([35, 45, 55, 65, 75])

marks[marks < 50] = 0

print("Conditional Replacement:", marks)

sample = np.array([10, 20, 30, 40, 50])

print("Take:", np.take(sample, [0, 2, 4]))

np.put(sample, [0, 2], [100, 300])

print("After Put:", sample)

print("\nModule 03 Completed Successfully!")