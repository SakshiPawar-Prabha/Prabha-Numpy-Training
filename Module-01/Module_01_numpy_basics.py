# PRABHA TECHNOLOGY PRIVATE LIMITED
# Internship Programme 2026-27
# Module 01: NumPy Introduction and Setup

# 1. Import NumPy
import numpy as np

print("NumPy Version:", np.__version__)


# 2. Overview of Numerical Computing
# NumPy is a Python library used for numerical and scientific computing.

numbers = np.array([10, 20, 30, 40, 50])

print("\nNumerical Computing:")
print(numbers)


# 3. Python Lists vs NumPy Arrays

python_list = [10, 20, 30, 40]
numpy_array = np.array([10, 20, 30, 40])

print("\nPython List:", python_list)
print("NumPy Array:", numpy_array)

# List repetition
print("List Repetition:", python_list * 2)

# Array multiplication
print("Array Multiplication:", numpy_array * 2)


# 4. Role of NumPy in AI and ML
# NumPy is used for:
# - Handling datasets
# - Numerical calculations
# - Data preprocessing
# - Matrix operations
# - Machine Learning computations

features = np.array([[1, 2], [3, 4], [5, 6]])
weights = np.array([0.5, 0.8])

predictions = np.dot(features, weights)

print("\nAI/ML Example:")
print("Features:\n", features)
print("Weights:", weights)
print("Predictions:", predictions)


# 5. Installation
# Install NumPy using terminal:
# pip install numpy
#
# Virtual Environment:
# python -m venv myenv
#
# Activate on Windows:
# myenv\Scripts\activate
#
# Then install:
# pip install numpy


# 6. Creating NumPy Arrays

one_dimensional = np.array([10, 20, 30])

two_dimensional = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

three_dimensional = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print("\n1D Array:\n", one_dimensional)
print("2D Array:\n", two_dimensional)
print("3D Array:\n", three_dimensional)


# 7. Understanding ndarray
# ndarray means N-dimensional array.
# It stores elements of the same data type.

array = np.array([10, 20, 30, 40])

print("\nArray Type:", type(array))
print("Array:", array)


# 8. Dimensions, Axes and Shape

matrix = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print("\nMatrix:\n", matrix)
print("Number of Dimensions:", matrix.ndim)
print("Shape:", matrix.shape)

# Axis 0 represents rows.
# Axis 1 represents columns.

print("Sum along Axis 0:", np.sum(matrix, axis=0))
print("Sum along Axis 1:", np.sum(matrix, axis=1))


# 9. Array Inspection and Attributes

data = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print("\nArray Inspection:")
print("Array:\n", data)
print("ndim:", data.ndim)
print("shape:", data.shape)
print("size:", data.size)
print("dtype:", data.dtype)
print("itemsize:", data.itemsize, "bytes")
print("nbytes:", data.nbytes, "bytes")


print("\nModule 01 Completed Successfully!")