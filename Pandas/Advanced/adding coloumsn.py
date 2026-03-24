import pandas as pd 
data = {
    "Name" : ['khushal','chirag','vedant','abhinav','rohit'],
    "Age"  : [19,20,18,18,18],
    "Salary" : [177,12,48,69,34]   #in LPA 
}
df = pd.DataFrame(data)
print(df)

# Adding coloumn 
df["Bonus"] = df['Salary'] * 0.1
print(df)
# using insert
df.insert(0,"ID",[1,2,3,4,5])
print(df)