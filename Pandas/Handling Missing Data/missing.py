import pandas as pd 
data = {
    "Name" : ['khushal','Chirag','vedant','abhinav','rohit'],
    "Age"  : [19,20,18,None,18],
    "Salary" : [177,None,48,69,34],   #in LPA 
    "Bonus" : [23,None,12,25,None]
}
df = pd.DataFrame(data)
print(df)
# Detects all missing value
print(df.isnull())

# Number of missing values 
print(df.isnull().sum())