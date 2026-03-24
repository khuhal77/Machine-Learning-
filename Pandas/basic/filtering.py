import pandas as pd 
df = pd.read_excel("basic\salsheet.xlsx")
# filtering rows based on multiple given conditions 
sal = df[(df["Salary"]>20)&(df["Salary"]<80)]
print("salary between 20lpa to 80lpa")
print(sal)
print("Name of all employees")
subset = df[["Name","Salary"]] #coloums subsets
print(subset)
# Using OR conditions 
bon = df[(df["Salary"]>40)|(df["Age"]<19)]
print(bon)