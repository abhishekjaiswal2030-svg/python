import numpy as np
a=np.array([1,2,3,4,5,6,7,8])
print(a.shape)
b = np.array([[5, 6, 9, 8],
             [5, 2, 9, 4]])
print(b.shape)#row 2 column 4
c= np.array([
    [
        [1, 2, 3,4],
        [4, 5, 6,4]
    ],
    [
        [7, 8,50,3],
        [10, 11, 12,3]
    ],
    [
        [1,2,3,4],
        [1,2,3,4]
    ]

])
print(c.shape)#3 layers, 2 rows in each layer, 4 columns
print(sum(c))