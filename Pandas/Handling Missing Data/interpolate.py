import pandas as pd 
data = { 
    "Time" : [1,2,3,5,6,4],
    "Value" : [10,None,30,None,70,60]
}
df = pd.DataFrame(data)
print("before interpolation") 
print(df)

print("after interpolation") 
df['Value'] = df['Value'].interpolate(method='linear')
print(df)