import numpy as np
arr = np.array([1,2,3,4,5])
print(arr)
print(type(arr))

# Dimensions of Array:
# 0-Dimensional Array(scalar):
arr = np.array(30)
print(arr)
print(arr.ndim)

# 1-Dimenional Array(vector): []
arr = np.array([1,2,3])
print(arr)
print(arr.ndim)


# 2-Dimensional Array(Matrix):[[]]
arr = np.array([[1,2,3],[4,5,6]])
print(arr)
print(arr.ndim)

# 3-Dimensional Array:
arr = np.array([[[1,2],[3,4],[5,6],[7,8]]])
print(arr)
print(arr.ndim)
# Higher dimension Array:
arr = np.array([1,2,3,4],ndmin=5)
print(arr)
print('Number of Dimensions:',arr.ndim)