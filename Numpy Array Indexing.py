# Access Array Elements:
import numpy as np
arr = np.array([2,4,6,8])
print(arr)
print(arr[2])
print(arr[0]+arr[2])
print(arr[0]-arr[2])
print(arr[0]*arr[2])
print(arr[0]/arr[2])


# Acess 2-D Array:
import numpy as np
arr = np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(arr[0,2])
print(arr[1,3])

# 3-D Array:
import numpy as np
arr = np.array([[[1,2,3],[4,5,6],[7,8,9],[10,11,12]]])
print(arr[0,1,2])

# Negative Indexing:
import numpy as np
arr = np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(arr[1,1])
print(arr[1,-1])
print(arr[0,-3])