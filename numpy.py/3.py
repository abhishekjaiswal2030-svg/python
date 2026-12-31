import numpy as np
a=np.array([[8,5,4,2],[9,6,5,4],[9,8,3,9]])
print(np.sort(a))
print('-------------------')
print(np.argsort(a))
# print(a.shape)
# print(a.sum(axis=0)) # COLUMN 26
# print(a.sum(axis=1))  # ROW 19
# b=np.array([
#     [
#         [2,3,5,6],
#         [5,6,9,7]
#     ],
#     [
#         [5,9,7,32],
#         [4,6,5,8]
#     ],
#     [
#         [6,8,9,3],
#         [9,87,23,1]
#     ]
# ])
# print(b.shape)
# print('===================================')
# print(b.sum(axis=0))
# print(b.sum(axis=1))
# print('===================================')
# print(b+np.array([10,10,10,10]))