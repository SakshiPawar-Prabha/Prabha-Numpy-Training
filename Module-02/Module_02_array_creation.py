import numpy as np

print("NumPy Version:", np.__version__)

# 1. Creating Arrays from Python Objects
print("\n1. Arrays from Python Objects")

list_array = np.array([10, 20, 30, 40])
tuple_array = np.array((50, 60, 70, 80))
nested_array = np.array([[1, 2, 3], [4, 5, 6]])

print("List Array:", list_array)
print("Tuple Array:", tuple_array)
print("Nested Array:\n", nested_array)

asarray_array = np.asarray([100, 200, 300])
print("Asarray:", asarray_array)


# 2. Initialized Arrays
print("\n2. Initialized Arrays")

zeros_array = np.zeros((2, 3))
ones_array = np.ones((2, 3))
full_array = np.full((2, 3), 7)
empty_array = np.empty((2, 2))
eye_array = np.eye(3)
identity_array = np.identity(3)

print("Zeros:\n", zeros_array)
print("Ones:\n", ones_array)
print("Full:\n", full_array)
print("Empty:\n", empty_array)
print("Eye:\n", eye_array)
print("Identity:\n", identity_array)


# 3. Sequence Arrays
print("\n3. Sequence Arrays")

range_array = np.arange(1, 11, 2)
linear_array = np.linspace(0, 10, 5)
endpoint_false = np.linspace(0, 10, 5, endpoint=False)

print("Arange:", range_array)
print("Linspace:", linear_array)
print("Endpoint False:", endpoint_false)


# 4. Data Types
print("\n4. NumPy Data Types")

integer_array = np.array([1, 2, 3], dtype=np.int32)
float_array = np.array([1.1, 2.2, 3.3], dtype=np.float64)
complex_array = np.array([1 + 2j, 3 + 4j])
boolean_array = np.array([True, False, True])
string_array = np.array(["AI", "ML", "Python"])

print("Integer:", integer_array, integer_array.dtype)
print("Float:", float_array, float_array.dtype)
print("Complex:", complex_array, complex_array.dtype)
print("Boolean:", boolean_array, boolean_array.dtype)
print("String:", string_array, string_array.dtype)

original_array = np.array([10.5, 20.5, 30.5])
converted_array = original_array.astype(int)

print("Original Array:", original_array)
print("After astype(int):", converted_array)


# 5. Like Arrays
print("\n5. Like Arrays")

sample_array = np.array([[1, 2, 3], [4, 5, 6]])

print("Original:\n", sample_array)
print("Zeros Like:\n", np.zeros_like(sample_array))
print("Ones Like:\n", np.ones_like(sample_array))
print("Full Like:\n", np.full_like(sample_array, 9))

print("\nModule 02 Completed Successfully!")