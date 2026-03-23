import numpy as np
arr = np.array([1,2,3,4,5,6,7])
print(arr[1:5])
print(arr[:6])
print(arr[1:])
print(arr[0:5:2])
print(arr[:6:3])
print(arr[0::2])
print(arr[3:6:])

# Negative Indexing :
import numpy as np
arr = np.array([1,2,3,4,5,6,7])
print(arr[-4:-1]) # -1 is not included.

# Slicing 2D Array:
import numpy as np
arr = np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(arr[0,1:5])
print(arr[1,0:3])

import numpy as np
arr = np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(arr[0:2, 2])