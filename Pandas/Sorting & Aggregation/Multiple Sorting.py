import pandas as pd 
data = { 
    "Name" : ['Khushal','Narendra','Rahul'],
    "Age"  : [19,71,11],
    "Salary" : [277,18,0.01] #in LPA
}
df = pd.DataFrame(data)

df.sort_values(by=['Age','Salary'], ascending=[True,False],inplace=True)
print(df)