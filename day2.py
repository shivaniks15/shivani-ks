import numpy as np
numbers = []
for i in range(4):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)
arr = np.array(numbers)
print("Numbers:", arr)
print("Maximum number:", np.max(arr))
print("Minimum number:", np.min(arr))