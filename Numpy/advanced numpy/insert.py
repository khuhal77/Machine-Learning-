import numpy as np 
"""
np.insert(arr,index,value,axis=none)
"""
arr = np.array([2,3,5,4,3,3])
new = np.insert(arr,3,7)
print(new)

"""
insert in 2D
"""
arr_2D = np.array([[1,3,4],[3,53,22]])
new_2D = np.insert(arr_2D,1,[4,2,2],axis=0)
print(new_2D)