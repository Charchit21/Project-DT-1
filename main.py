
import numpy as np


arr1 = np.array([10, 20, 30, 40])
arr2 = np.array([1, 2, 3, 4])

print("Array 1:", arr1)
print("Array 2:", arr2)


addition = arr1 + arr2
print("\nAddition:", addition)


subtraction = arr1 - arr2
print("Subtraction:", subtraction)


multiplication = arr1 * arr2
print("Multiplication:", multiplication)


division = arr1 / arr2
print("Division:", division)


square = np.square(arr1)
print("\nSquare of Array 1:", square)


mean_value = np.mean(arr1)
print("Mean of Array 1:", mean_value)


print("Maximum value:", np.max(arr1))
print("Minimum value:", np.min(arr1))


print("Sum of elements:", np.sum(arr1))