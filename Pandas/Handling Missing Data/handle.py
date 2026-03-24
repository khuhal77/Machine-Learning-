import pandas as pd 
data = {
    "Name" : ['khushal','Chirag','vedant','abhinav','rohit'],
    "Age"  : [19,20,18,None,18],
    "Salary" : [177,None,48,69,34],   #in LPA 
    "Bonus" : [23,None,12,25,None]
}
df = pd.DataFrame(data)
print(df)

# removing row (axis = 0 )/columns (axis = 1) with missing value
# df.dropna(inplace=True) is handling both rows and coloumns

df.dropna(axis= 0,inplace=True)
print(df)

