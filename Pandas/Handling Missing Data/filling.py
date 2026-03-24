import pandas as pd 
data = {
    "Name" : ['khushal','Chirag','vedant','abhinav','rohit'],
    "Age"  : [19,20,18,None,18],
    "Salary" : [177,None,48,69,34],   #in LPA 
    "Bonus" : [23,None,12,25,None]
}
df = pd.DataFrame(data)
print(df)

#df.fillna(value,inplace=True)

df['Age'].fillna( df['Age'].mean(), inplace = True)
df['Salary'].fillna( df['Salary'].mean(), inplace = True)
df['Bonus'].fillna( df['Bonus'].mean(), inplace = True)

# df[''].fillna(df[''],inplace=True)
print(df)