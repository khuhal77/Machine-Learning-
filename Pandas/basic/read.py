import pandas as pd 
df1 = pd.read_csv("D:\Coding\ml\Pandas\sales_data_sample.csv", encoding="latin1")
# print(df1)
# df2 = pd.read_excel("SampleSuperstore.xlsx")
df2 = pd.read_json("D:\Coding\ml\Pandas\sample_Data.json")
print(df2)
