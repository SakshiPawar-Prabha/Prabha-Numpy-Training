import numpy as np

print("NumPy Version:", np.__version__)

# 1. Reshaping Arrays
print("\n1. Reshaping Arrays")

arr = np.arange(1, 13)

print("Original Array:", arr)
print("Reshape 3x4:\n", arr.reshape(3, 4))
print("Reshape 2x6:\n", arr.reshape(2, 6))
print("Inferred Dimension:\n", arr.reshape(3, -1))

resized = np.resize(arr, (2, 3))
print("Resized Array:\n", resized)


# 2. Flattening Arrays
print("\n2. Flattening Arrays")

matrix = np.array([[1, 2, 3], [4, 5, 6]])

print("Original Matrix:\n", matrix)
print("Ravel:", matrix.ravel())
print("Flatten:", matrix.flatten())

view_array = matrix.ravel()
view_array[0] = 100

print("After Modifying Ravel:\n", matrix)

copy_array = matrix.flatten()
copy_array[0] = 999

print("After Modifying Flatten:\n", matrix)
print("Flatten Copy:", copy_array)


# 3. Axis Changes
print("\n3. Axis Changes")

data = np.array([[1, 2, 3], [4, 5, 6]])

print("Original:\n", data)
print("Transpose:\n", np.transpose(data))
print("Using .T:\n", data.T)

three_d = np.arange(24).reshape(2, 3, 4)

print("3D Shape:", three_d.shape)
print("Swap Axes Shape:", np.swapaxes(three_d, 0, 2).shape)
print("Move Axis Shape:", np.moveaxis(three_d, 0, 2).shape)


# 4. Adding and Removing Dimensions
print("\n4. Adding and Removing Dimensions")

arr = np.array([10, 20, 30])

expanded = np.expand_dims(arr, axis=0)

print("Original Shape:", arr.shape)
print("Expanded Shape:", expanded.shape)
print("Expanded Array:\n", expanded)

new_axis_array = arr[np.newaxis, :]
print("Using Newaxis:\n", new_axis_array)

squeezed = np.squeeze(expanded)
print("Squeezed Shape:", squeezed.shape)


# 5. Combining and Splitting Arrays
print("\n5. Combining and Splitting Arrays")

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("Concatenate:", np.concatenate((a, b)))
print("Stack:\n", np.stack((a, b)))
print("Vertical Stack:\n", np.vstack((a, b)))
print("Horizontal Stack:", np.hstack((a, b)))

split_array = np.array([10, 20, 30, 40, 50, 60])

print("Split:", np.split(split_array, 3))

print("\nModule 04 Completed Successfully!")