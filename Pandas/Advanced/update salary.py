import pandas as pd 
data = {
    "Name" : ['khushal','chirag','vedant','abhinav','rohit'],
    "Age"  : [19,20,18,18,18],
    "Salary" : [177,12,48,69,34]   #in LPA 
}
df = pd.DataFrame(data)
print(df)

# updating salary by five percent 
df['Salary'] += df['Salary']*0.05
print(df)


