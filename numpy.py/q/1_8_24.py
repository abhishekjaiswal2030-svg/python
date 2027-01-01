'''
Section 2: Array Creation and Dimensions
7. Explain how to create a NumPy array using np.array(). Write a program to create an array containing 10 elements.
'''
import numpy as np
k=np.array([2,3,1,4,5,6,7,8,9,10])

# 8. What is a one-dimensional (1D) array? Create a 1D array and explain its shape.

print('==========')
a=np.array([10,20,30,40])
b=np.array([1,2,3,4])
print(b.shape)

# 9. What is a two-dimensional (2D) array? Create a 2D array containing 3 rows and 4 columns.

print('==========')
c=np.array([
    [7,8,9,4],
    [4,5,6,8],
    [85,9,21,14]
])
print(c.shape)

# 10. What is a three-dimensional (3D) array? Create a 3D array and explain its dimensions.

print('==========')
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

print('==========')
print(f'1D == {a.shape}, 2D == {c.shape}, and 3D == {d.shape}')

# 12. Explain the shape attribute in NumPy. Write a program to find the shape of a 1D and 2D array.

print('==========')
print(f'1D == {a.shape}, 2D == {c.shape}')

# 13. Explain element-wise arithmetic operations in NumPy. Demonstrate addition, subtraction, multiplication,
# division, and power using two arrays.

print('==========')
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a**b)

# 14. What are scalar operations in NumPy? Write a program to add 10 and multiply 5 with every element of an array.

print('==========')
addmulti=(a+10)*5
print(addmulti)

# 15. Explain comparison operations in NumPy. Demonstrate the use of >, ==, and != operators with examples.

print('==========')
print(a>b)
print(a==b)
print(a!=b)

# 16. What are aggregation functions in NumPy? Explain the following functions with examples: sum(), mean(),max(), min(), and std().

print('==========')
print(b.sum())
print(a.max())
print(a.min())
print(a.mean()) ###########     AVERAGE
print(a.std())

# 17. Explain the difference between axis=0 and axis=1 in a 2D NumPy array with a suitable example.

print('==========')
print(c.sum(axis=0))
print(c.sum(axis=1))

# 18. What is broadcasting in NumPy? Explain how broadcasting works when performing operations between arrays of different shapes.

print('==========')
print(c+np.array([10,10,10,10]))

# 19. Explain the reshape() function. Write a program to convert a 1D array of 12 elements into a 2D array of 3 rows and 4 columns.

print('==========')
l=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
print(l.reshape(3,4))

# 20. What is the difference between flatten() and reshape() in NumPy? Explain with examples.

print('================')
gg=np.array([2,5,6,7,8,5])
gr=gg.reshape(2,3)
print(gr)#reshape And
gfl=gr.flatten(order='C')
print(gfl)
gfla=gr.flatten(order='F')
print(gfla)

# 21. Explain the following mathematical functions with suitable examples: np.sqrt(), np.log(), np.exp(),and np.sin().

print('==========')
r= np.array([1, 4, 9, 16, 25])
ro= np.sqrt(r)
print(ro)

# 22. What are matrix operations in NumPy? Differentiate between element-wise multiplication (*) and matrix multiplication (@).

print('==========')
ab=np.array([2,3])
ba=np.array([4,5])
print(ab*ba)
print(ab@ba)

# 23. Explain the np.sort() and np.argsort() functions. Write a program to sort an array and display the indices of its sorted elements.

print('==========')
print(k)
print(np.sort(k))
print(np.argsort(k))#index deta hai kon first hai ya last 

# 24. What is the np.where() function? Write a program to find all elements greater than 50 from a given NumPy array.

print('==========')
w=(np.where(k>5))
print(w)
print(k[w])

