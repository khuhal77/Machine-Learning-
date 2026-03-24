import numpy as np  
# 1-D Array 
a = np.array([1,3,4,53,3])
print(a)

# 2_D Array 
matrix = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(matrix)

#With default values 
matr = np.zeros((3,3))      #(3)--> 1d (3,3)-->2d
print(matr)
matr = np.ones((2,3))
print(matr)

#full(shape , value)
matrr = np.full((3,2),7)
print(matrr)

#creating sequence of numbers 
arr = np.arange(1,10,2)
print(arr)

arr_2d = np.array([[1,2,3],[2,4,5],[4,3,2]])
print(arr_2d.shape)

#checking data type 
print(arr_2d.dtype)

#changing data type 
ar = np.array([1.23,23.3,234.4])
int_ar= ar.astype(int)
print(int_ar)

print(ar+2)
print(ar*2)
print(ar/2)
print(ar[0]+32)


