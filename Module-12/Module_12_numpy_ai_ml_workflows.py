# Module 12: NumPy for AI/ML Workflows
# NumPy Training - Prabha Technology

import numpy as np

print("NumPy Version:", np.__version__)

# 1. Dataset Representation
print("\n1. DATASET REPRESENTATION")

# Rows represent samples and columns represent features
X = np.array([
    [85, 90],
    [75, 80],
    [95, 88],
    [60, 70],
    [80, 85]
])

# Target values
y = np.array([1, 0, 1, 0, 1])

print("Feature Matrix (X):\n", X)
print("Target Array (y):", y)
print("X Shape:", X.shape)
print("y Shape:", y.shape)
print("Number of Samples:", X.shape[0])
print("Number of Features:", X.shape[1])


# 2. Data Preprocessing
print("\n2. DATA PREPROCESSING")

# Min-Max Scaling
minimum = X.min(axis=0)
maximum = X.max(axis=0)

min_max_scaled = (X - minimum) / (maximum - minimum)

print("Min-Max Scaled Data:\n", min_max_scaled)

# Standardization
mean = X.mean(axis=0)
std = X.std(axis=0)

standardized = (X - mean) / std

print("Standardized Data:\n", standardized)

# One-Hot Encoding Concept
categories = np.array([0, 1, 2, 1, 0])

one_hot_encoded = np.eye(3)[categories]

print("Original Categories:", categories)
print("One-Hot Encoded Data:\n", one_hot_encoded)


# 3. Data Preparation: Train-Test Split
print("\n3. DATA PREPARATION")

np.random.seed(42)

indices = np.random.permutation(len(X))

train_size = int(0.8 * len(X))

train_indices = indices[:train_size]
test_indices = indices[train_size:]

X_train = X[train_indices]
X_test = X[test_indices]

y_train = y[train_indices]
y_test = y[test_indices]

print("Random Indices:", indices)
print("Training Features:\n", X_train)
print("Testing Features:\n", X_test)
print("Training Targets:", y_train)
print("Testing Targets:", y_test)

print("Training Samples:", len(X_train))
print("Testing Samples:", len(X_test))


# 4. Model Computations
print("\n4. MODEL COMPUTATIONS")

# Weighted Sum
weights = np.array([0.5, 0.5])
bias = 2

weighted_sum = np.dot(X, weights) + bias

print("Weights:", weights)
print("Bias:", bias)
print("Weighted Sum:", weighted_sum)

# Linear Regression Predictions
predictions = np.dot(X, weights) + bias

print("Predictions:", predictions)

# Mean Squared Error (MSE)
actual_values = np.array([88, 78, 93, 68, 83])

mse = np.mean((actual_values - predictions) ** 2)

print("Actual Values:", actual_values)
print("Mean Squared Error:", mse)


# 5. Optimization: Gradient Descent
print("\n5. OPTIMIZATION")

# Simple linear regression example
x = np.array([1, 2, 3, 4, 5], dtype=float)
actual = np.array([3, 5, 7, 9, 11], dtype=float)

weight = 0.0
bias = 0.0
learning_rate = 0.01
epochs = 1000
n = len(x)

for epoch in range(epochs):

    # Predictions
    predicted = weight * x + bias

    # Error
    error = predicted - actual

    # Vectorized gradients
    dw = (2 / n) * np.sum(error * x)
    db = (2 / n) * np.sum(error)

    # Update parameters
    weight = weight - learning_rate * dw
    bias = bias - learning_rate * db

    # Mean Squared Error
    loss = np.mean(error ** 2)

print("Final Weight:", weight)
print("Final Bias:", bias)
print("Final Loss (MSE):", loss)

print("\nModule 12 Completed Successfully!")