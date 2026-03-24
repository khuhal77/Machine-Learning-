import pandas as pd
data = {
    "Name" : ["khushal","modi","rahul"],
    "Age"  : [19,71,12],
    "City" : ["Indore","Ahmedabad","Italy"]
}
df = pd.DataFrame(data)
print(df)
df.to_excel("satta.xlsx")