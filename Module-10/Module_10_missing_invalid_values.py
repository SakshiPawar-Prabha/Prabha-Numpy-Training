# Module 10: Handling Missing and Invalid Values
# NumPy Training - Prabha Technology

import numpy as np

print("NumPy Version:", np.__version__)

# 1. Missing Data: NaN, Infinity
print("\n1. MISSING DATA")

data = np.array([10, 20, np.nan, 40, np.inf, -np.inf])

print("Original Data:", data)
print("NaN Values:", np.isnan(data))
print("Infinite Values:", np.isinf(data))
print("Finite Values:", np.isfinite(data))


# 2. NaN-aware Statistics
print("\n2. NaN-AWARE STATISTICS")

values = np.array([10, 20, np.nan, 30, 40])

print("Data:", values)
print("NaN Mean:", np.nanmean(values))
print("NaN Median:", np.nanmedian(values))
print("NaN Standard Deviation:", np.nanstd(values))
print("NaN Sum:", np.nansum(values))


# 3. Data Cleaning
print("\n3. DATA CLEANING")

data = np.array([10, 20, np.nan, 40, np.inf, -np.inf])

# Boolean mask
valid_mask = np.isfinite(data)

print("Original Data:", data)
print("Valid Data Mask:", valid_mask)
print("Clean Data:", data[valid_mask])

# Replace NaN and Infinity
cleaned_data = np.nan_to_num(
    data,
    nan=0,
    posinf=100,
    neginf=-100
)

print("After nan_to_num:", cleaned_data)

# Replace NaN with computed mean
values = np.array([10, 20, np.nan, 40, 50])

mean_value = np.nanmean(values)
values[np.isnan(values)] = mean_value

print("Mean Value:", mean_value)
print("Data After Mean Replacement:", values)


# 4. Numerical Considerations
print("\n4. NUMERICAL CONSIDERATIONS")

a = np.array([0.1 + 0.2, 1.0, 2.0])
b = np.array([0.3, 1.0, 2.0])

# Floating-point precision
print("Array A:", a)
print("Array B:", b)
print("Direct Comparison:", a == b)

# isclose()
print("Is Close:", np.isclose(a, b))

# allclose()
print("All Close:", np.allclose(a, b))

# Overflow
large_number = np.array([100, 200]).astype(np.int8)
with np.errstate(over='ignore'):
    overflow_result = large_number * 2

print("Original Values:", large_number)
print("After Overflow:", overflow_result)

print("\nModule 10 Completed Successfully!")