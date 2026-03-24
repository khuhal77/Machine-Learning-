import pandas as pd 
data = {
    "Name" : ['khushal','chirag','vedant','abhinav','rohit'],
    "Age"  : [19,20,18,18,18],
    "Salary" : [177,12,48,69,34],   #in LPA 
    "Bonus" : [23,12,12,25,8]
}
df = pd.DataFrame(data)
print(df)

# Removing multiple columns Name and Age 
df.drop(columns= ["Name",'Age'],inplace=True)
print(df)