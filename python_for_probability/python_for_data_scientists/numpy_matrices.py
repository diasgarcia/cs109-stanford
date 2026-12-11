import numpy as np

my_array = np.array([[1, 2, 3],
                     [4, 5, 6]])

# shape (rows, columns)
print(my_array.shape)         # (2, 3)

# index (row 0, column 1)
print(my_array[0, 1])         # 2

# slice (row 0, all columns)
print(my_array[0, :])         # [1 2 3]

# transpose
print(my_array.T)             # [[1 4] [2 5] [3 6]]
print(my_array.transpose())   # [[1 4] [2 5] [3 6]]

# add
print(my_array + my_array)    # [[ 2  4  6] [ 8 10 12]]

# subtract
print(my_array - my_array)    # [[0 0 0] [0 0 0]]

# multiply (element-wise)
print(my_array * my_array)    # [[ 1  4  9] [16 25 36]]

# divide (element-wise)
print(my_array / my_array)    # [[1. 1. 1.] [1. 1. 1.]]

# dot product
print(np.dot(my_array, my_array.T))     # [[14 32] [32 77]]

# matrix multiplication
print(np.matmul(my_array, my_array.T))  # [[14 32] [32 77]]

# mean
print(my_array.mean())        # 3.5

# min
print(my_array.min())         # 1

# max
print(my_array.max())         # 6

# sum
print(my_array.sum())         # 21

# standard deviation
print(my_array.std())         # 1.707825127659933
