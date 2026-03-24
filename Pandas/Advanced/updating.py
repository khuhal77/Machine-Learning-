import pandas as pd 
data = {
    "Name" : ['khushal','chirag','vedant','abhinav','rohit'],
    "Age"  : [19,20,18,18,18],
    "Salary" : [177,12,48,69,34]   #in LPA 
}
df = pd.DataFrame(data)
print(df)
# updating column
df.loc[1,'Age'] = 22
print(df)

