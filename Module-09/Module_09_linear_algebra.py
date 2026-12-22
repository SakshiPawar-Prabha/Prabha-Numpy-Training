# Module 09: Linear Algebra
# NumPy Training - Prabha Technology

import numpy as np

print("NumPy Version:", np.__version__)

# 1. Vector Operations
print("\n1. VECTOR OPERATIONS")

v1 = np.array([2, 3, 4])
v2 = np.array([5, 6, 7])

print("Vector 1:", v1)
print("Vector 2:", v2)
print("Dot Product:", np.dot(v1, v2))
print("Inner Product:", np.inner(v1, v2))
print("Outer Product:\n", np.outer(v1, v2))
print("Vector Norm:", np.linalg.norm(v1))


# 2. Matrix Operations
print("\n2. MATRIX OPERATIONS")

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Matrix A:\n", A)
print("Matrix B:\n", B)
print("Matrix Multiplication (@):\n", A @ B)
print("Matmul:\n", np.matmul(A, B))
print("Transpose of A:\n", A.T)


# 3. Linear Systems
print("\n3. LINEAR SYSTEMS")

M = np.array([[2, 1], [1, 3]])
b = np.array([8, 13])

solution = np.linalg.solve(M, b)

print("Solution:", solution)
print("Determinant:", np.linalg.det(M))
print("Rank:", np.linalg.matrix_rank(M))
print("Inverse:\n", np.linalg.inv(M))


# 4. Matrix Decompositions
print("\n4. MATRIX DECOMPOSITIONS")

eigenvalues, eigenvectors = np.linalg.eig(A)

print("Eigenvalues:", eigenvalues)
print("Eigenvectors:\n", eigenvectors)

U, S, VT = np.linalg.svd(A)

print("U Matrix:\n", U)
print("Singular Values:", S)
print("VT Matrix:\n", VT)


# 5. Distance Measures
print("\n5. DISTANCE MEASURES")

p1 = np.array([1, 2, 3])
p2 = np.array([4, 5, 6])

euclidean_distance = np.linalg.norm(p1 - p2)
dot_product = np.dot(p1, p2)

cosine_similarity = dot_product / (
    np.linalg.norm(p1) * np.linalg.norm(p2)
)

print("Euclidean Distance:", euclidean_distance)
print("Dot Product:", dot_product)
print("Cosine Similarity:", cosine_similarity)

print("\nModule 09 Completed Successfully!")