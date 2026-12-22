import numpy as np

print("NumPy Version:", np.__version__)

# 1. Elementwise Arithmetic Operations
print("\n1. Elementwise Arithmetic Operations")

a = np.array([10, 20, 30, 40])
b = np.array([2, 4, 5, 8])

print("Array A:", a)
print("Array B:", b)
print("Addition:", np.add(a, b))
print("Subtraction:", np.subtract(a, b))
print("Multiplication:", np.multiply(a, b))
print("Division:", np.divide(a, b))
print("Power:", np.power(a, 2))
print("Modulus:", np.mod(a, b))


# 2. Universal Functions (Ufuncs)
print("\n2. Universal Functions")

values = np.array([1, 4, 9, 16, 25])

print("Original:", values)
print("Square Root:", np.sqrt(values))
print("Exponential:", np.exp(np.array([1, 2, 3])))
print("Natural Log:", np.log(values))
print("Absolute:", np.abs(np.array([-10, -20, 30])))
print("Add Ufunc:", np.add(a, b))
print("Multiply Ufunc:", np.multiply(a, b))


# 3. Broadcasting
print("\n3. Broadcasting")

matrix = np.array([[1, 2, 3], [4, 5, 6]])
scalar = 10
vector = np.array([10, 20, 30])

print("Original Matrix:\n", matrix)
print("Scalar Addition:\n", matrix + scalar)
print("Vector Addition:\n", matrix + vector)

column = np.array([[10], [20]])
print("Column Broadcasting:\n", matrix + column)

print("Matrix Shape:", matrix.shape)
print("Vector Shape:", vector.shape)


# 4. Comparison and Logical Operations
print("\n4. Comparison and Logical Operations")

x = np.array([10, 20, 30, 40])
y = np.array([15, 20, 25, 40])

print("Equal:", np.equal(x, y))
print("Greater:", np.greater(x, y))
print("Logical AND:", np.logical_and(x > 15, x < 40))
print("Logical OR:", np.logical_or(x < 15, x > 35))
print("Logical NOT:", np.logical_not(x > 20))


# 5. Rounding and Clipping
print("\n5. Rounding and Clipping")

numbers = np.array([1.234, 2.567, 3.891, 4.456])

print("Original:", numbers)
print("Round:", np.round(numbers, 2))
print("Floor:", np.floor(numbers))
print("Ceil:", np.ceil(numbers))

scores = np.array([25, 45, 75, 110, -10])
print("Original Scores:", scores)
print("Clipped Scores:", np.clip(scores, 0, 100))

print("\nModule 05 Completed Successfully!")