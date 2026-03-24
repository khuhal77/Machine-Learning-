import numpy as np 
#merge ->stack 
arr= np.array([1,2,3])
arrr=np.array([3,5,4])

print(np.vstack((arr,arrr)))
print(np.hstack((arr,arrr)))
