import numpy as np


scalar = 25

vector = np.array([10,20,30,40])

A = np.array([2, 4, 6])
B = np.array([1, 3, 5])

X = np.array([3, 5, 7])
Y = np.array([2, 4, 6])

matrix = np.array([
    [10 , 20, 30],
    [40, 50, 60]
])

M = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

N = np.array([
    [7, 8],
    [9, 10],
    [11, 12]
])


print(np.transpose(M))
print(M.T)
print(np.shape(M.T))
print(M.T.T)



# mat_product = np.matmul(M, N)
# mat_product2 = M @ N

# print(np.shape(M))
# print(np.shape(N))
# print(mat_product)
# print(mat_product2)


# element_product = X * Y
# manual_dot_product = np.sum(X * Y)
# builtin_dot = np.dot(X,Y)
# is_same = manual_dot_product == builtin_dot

# print(element_product)
# print(manual_dot_product)
# print(builtin_dot)
# print(is_same)

# vec_add = A + B
# vec_sub = A - B
# scalar_mul = 3 * A
# element_mult = A * B
# element_div = A / B

# print(vec_add)
# print(vec_sub)
# print(scalar_mul)
# print(element_mult)
# print(element_div)

# print(np.ndim(vector))
# print(np.shape(vector))
# print(np.size(vector))
# print(np.ndim(matrix))
# print(np.shape(matrix))
# print(np.size(matrix))

