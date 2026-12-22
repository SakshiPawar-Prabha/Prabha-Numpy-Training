# Module 11: Array Input/Output and Performance
# NumPy Training - Prabha Technology

import numpy as np
import os

print("NumPy Version:", np.__version__)

# 1. Text Data: loadtxt(), genfromtxt(), savetxt()
print("\n1. TEXT DATA")

text_data = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

np.savetxt("sample_data.csv", text_data, delimiter=",", fmt="%d")
loaded_data = np.loadtxt("sample_data.csv", delimiter=",")

print("Original Data:\n", text_data)
print("Loaded Using loadtxt():\n", loaded_data)

# genfromtxt() handles missing values
missing_file = "missing_data.csv"

with open(missing_file, "w") as file:
    file.write("10,20,30\n40,,60\n70,80,90")

generated_data = np.genfromtxt(
    missing_file,
    delimiter=",",
    filling_values=0
)

print("Loaded Using genfromtxt():\n", generated_data)


# 2. Binary Data: save(), load(), savez()
print("\n2. BINARY DATA")

array = np.array([10, 20, 30, 40, 50])

# Save and load .npy file
np.save("sample_array.npy", array)
loaded_array = np.load("sample_array.npy")

print("Original Array:", array)
print("Loaded .npy Array:", loaded_array)

# Save multiple arrays in .npz file
array1 = np.array([1, 2, 3])
array2 = np.array([4, 5, 6])

np.savez("sample_arrays.npz", first=array1, second=array2)

loaded_arrays = np.load("sample_arrays.npz")

print("First Array:", loaded_arrays["first"])
print("Second Array:", loaded_arrays["second"])


# 3. Memory Behavior: Views, Copies and Strides
print("\n3. MEMORY BEHAVIOR")

original = np.array([10, 20, 30, 40, 50])

view_array = original[1:4]
copy_array = original[1:4].copy()

print("Original Array:", original)
print("View Array:", view_array)
print("Copy Array:", copy_array)

view_array[0] = 99

print("After Modifying View:", original)
print("Copy Remains Unchanged:", copy_array)

print("Shares Memory:", np.shares_memory(original, view_array))
print("Strides:", original.strides)


# 4. Vectorization: Avoiding Python Loops
print("\n4. VECTORIZATION")

numbers = np.array([1, 2, 3, 4, 5])

# Vectorized operation
vectorized_result = numbers * 2

print("Original Numbers:", numbers)
print("Vectorized Multiplication:", vectorized_result)

# Broadcasting
matrix = np.array([[1, 2, 3], [4, 5, 6]])
vector = np.array([10, 20, 30])

print("Matrix:\n", matrix)
print("Vector:", vector)
print("Broadcasting Result:\n", matrix + vector)


# 5. Interoperability: NumPy and Pandas
print("\n5. NUMPY AND PANDAS")

try:
    import pandas as pd

    data = np.array([
        [85, 90],
        [75, 80],
        [95, 88]
    ])

    dataframe = pd.DataFrame(
        data,
        columns=["Maths", "Science"]
    )

    print("Pandas DataFrame:\n", dataframe)

    # Convert DataFrame into NumPy array
    numpy_array = dataframe.to_numpy()

    print("NumPy Array:\n", numpy_array)

    # Scikit-learn input example
    X = numpy_array
    y = np.array([1, 0, 1])

    print("Features (X):\n", X)
    print("Target (y):", y)

    print("Data is ready for Scikit-learn.")

except ImportError:
    print("Pandas is not installed. Skipping Pandas example.")


print("\nModule 11 Completed Successfully!")