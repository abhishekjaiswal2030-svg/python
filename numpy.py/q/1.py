'''
Section 2: Array Creation and Dimensions
7. Explain how to create a NumPy array using np.array(). Write a program to create an array containing 10 elements.
'''
import numpy as np
k=np.array([2,3,1,4,5,6,7,8,9,10])

# 8. What is a one-dimensional (1D) array? Create a 1D array and explain its shape.
a=np.array([10,20,30,40])
b=np.array([1,2,3,4])
print(b.shape)

# 9. What is a two-dimensional (2D) array? Create a 2D array containing 3 rows and 4 columns.
c=np.array([
    [7,8,9,4],
    [4,5,6,8],
    [85,9,21,14]
])
print(c.shape)
# 10. What is a three-dimensional (3D) array? Create a 3D array and explain its dimensions.
d=np.array([[
        [5,6,7,8],
        [4,7,9,6]
    ],
    [
        [5,6,7,8],
        [4,7,9,6]
    ],
    [
        [4,8,9,4],
        [5,9,3,6]
    ]
])
print(d.shape)

# 11. Differentiate between 1D, 2D, and 3D arrays with suitable examples.
print(f'1D == {a.shape}, 2D == {c.shape}, and 3D == {d.shape}')

# 12. Explain the shape attribute in NumPy. Write a program to find the shape of a 1D and 2D array.

print(f'1D == {a.shape}, 2D == {c.shape}')

# 13. Explain element-wise arithmetic operations in NumPy. Demonstrate addition, subtraction, multiplication,
# division, and power using two arrays.
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a**b)

# 14. What are scalar operations in NumPy? Write a program to add 10 and multiply 5 with every element of an array.
addmulti=(a+10)*5
print(addmulti)

# 15. Explain comparison operations in NumPy. Demonstrate the use of >, ==, and != operators with examples.

print(a>b)
print(a==b)
print(a!=b)

# 16. What are aggregation functions in NumPy? Explain the following functions with examples: sum(), mean(),max(), min(), and std().
print(b.sum())
print(a.max())
print(a.min())
print(a.mean()) ###########     AVERAGE
print(a.std())

# 17. Explain the difference between axis=0 and axis=1 in a 2D NumPy array with a suitable example.
print(c.sum(axis=0))
print(c.sum(axis=1))

# 18. What is broadcasting in NumPy? Explain how broadcasting works when performing operations between arrays of different shapes.
print(c+np.array([10,10,10,10]))

# 19. Explain the reshape() function. Write a program to convert a 1D array of 12 elements into a 2D array of 3 rows and 4 columns.
l=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
print(l.reshape(3,4))
