import pandas as pd 
df = pd.read_json("basic/sample_Data.json")
print('first 10 rows of data frame')
print(df.head(10))
print('last 10 rows of data frame')
print(df.tail(10))
