import pandas as pd 
data = {
    "Name" : ['khushal','chirag','vedant','abhinav','rohit'],
    "Age"  : [19,20,18,18,18],
    "Salary" : [177,12,48,69,34]   #in LPA 
}
df = pd.DataFrame(data)
df.to_excel("salsheet.xlsx",index=False)
print("Sample Data Frame")
print(df)
print('descriptive stats')  # ALL STATISTICAL PARAMETERS (:<)
print(df.describe())