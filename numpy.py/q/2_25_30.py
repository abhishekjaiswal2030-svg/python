
import numpy as np
# 25. Create a NumPy array containing the marks of five students in three subjects. Calculate the average marks of each student using NumPy.

print('=====================================================')
num=np.array([
    [80,88,82],
    [40,90,96],
    [96,98,99],
    [33,40,15],
    [10,8,9]
])
avg=num.mean(axis=1)
print(avg)
for i in avg:
    print(i)

# 26. Using a 2D NumPy array, calculate the average marks of each subject. Explain why axis=0 is used.

print('=====================================================')






