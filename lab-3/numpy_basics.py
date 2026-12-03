import numpy as np

# Creating arrays
arr = np.array([10, 20, 30, 40, 50])

print("Original Array:", arr)

# Basic operations
print("Addition:", arr + 5)
print("Subtraction:", arr - 5)
print("Multiplication:", arr * 2)
print("Division:", arr / 10)

# Array information
print("Array Dimension:", arr.ndim)
print("Array Size:", arr.size)
print("Array Shape:", arr.shape)

# Mathematical operations
print("Sum:", np.sum(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean:", np.mean(arr))