#Import module
import numpy as np

# ####

productionArray = np.array([
    [150.68, 207.99, 107.88, 58.99, 60.59],
    [20.89, 98.99, 258.62, 19.76, 101.59],
    [70.66, 190.10, 134.54, 200.14, 15.59],
    [10.52, 201.59, 140.55, 13.99, 45.98]
])

# Step 1:
print("Step 1")
print(productionArray.sum())
print()

# Step 2:
print("Step 2")
print(productionArray.min())
print(productionArray.max())
print()

# Step 3:
print("Step 3")
print(productionArray[productionArray >= 100])
print()

# Step 4:
print("Step 4")
print(productionArray.sum(axis=1))
print()

# Step 5:
print("Step 5")
transportCost = productionArray * 0.02
print(transportCost)
print(round(transportCost.sum(), 2))
print()

# Step 6:
print("Step 6")
netProduction = productionArray - transportCost
print(netProduction)
print()

# Step 7:
print("Step 7")
print(productionArray[[1, 3]])
print()

# Step 8:
print("Step 8")
newWell = np.array([17.89, 13.59, 107.89, 176.88, 56.78])
productionArray = np.vstack((productionArray, newWell))
print(productionArray)
print()

# Step 9:
print("Step 9")
print(productionArray)
productionArray[2, 3] = 20.14
print(productionArray)
