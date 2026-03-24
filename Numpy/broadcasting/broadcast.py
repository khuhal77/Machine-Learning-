import numpy as np 
prices = np.array([100,200,400])
discount = 10 
fp = prices - (prices*discount/100)
print(fp)