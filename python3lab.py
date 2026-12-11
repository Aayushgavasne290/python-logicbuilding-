#mathematical operations on arrays
import numpy as np
marks = np.array([85, 90, 78, 92, 88])

print(marks)
print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Standard Deviation:", np.std(marks))


print("Sum:", np.sum(marks))
print("Mean (axis=0):", marks.mean(axis=0))
print

