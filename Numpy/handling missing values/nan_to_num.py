import numpy as np 
arr = np.array([12,2,np.nan,34,53,np.nan,3])
res = np.nan_to_num(arr,nan=7)
print(res)
arrr = np.array([12,2,np.inf,34,53,-np.inf,3])
ress = np.nan_to_num(arrr, posinf=7,neginf=-1)
print(ress)
