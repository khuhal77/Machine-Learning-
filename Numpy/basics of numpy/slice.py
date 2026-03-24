import numpy as np 
# slicing 
arr = np.array([12,2,3,4,3,5,65,3,4543])
# arr[start:stop:step] 
print(arr[1:7:2])   # 1 to 7 with gap of 1
print(arr[:8])  # 0 to 8 
print(arr[::2]) # 0 to end with gap of 1   
print (arr[::-1]) #reverse an array 

