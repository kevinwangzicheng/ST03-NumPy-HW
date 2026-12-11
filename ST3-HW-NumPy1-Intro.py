#import module
import numpy as np

# Step 1:
print("Step 1")
arr1 = np.full((5, 4), 3)
print(arr1)
print()

# Step 2:
print("Step 2")
arr2 = np.arange(0, 100, 5)
print(arr2)
print()

# Step 3:
print("Step 3")
arr3 = arr2.reshape(5, 4)
print(arr3)
print()

# Step 4:
print("Step 4")
arr4 = arr3 * 4
print(arr4)
print()

# Step 5:
print("Step 5")
# print(arr1 * arr2)
print("Error: shapes (5,4) and (20,) could not be broadcast together")
print("4 and 20 don't match and neither is 1, so it can't broadcast")
print()

# Step 6:
print("Step 6")
arr6 = arr1 * arr3
print(arr6)
print("It works because arr3 is (5,4) now, same shape as arr1")
print()
