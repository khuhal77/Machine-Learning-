import pandas as pd 
data = { 
    "Name" : ['khushal','chirag','vedant','abhinav','rohit'],
    "Age"  : [19,20,18,18,18],
    "Salary" : [177,12,48,69,34]   #in LPA 
}
df = pd.DataFrame(data)
avg_salary = df['Salary'].mean()
print("average salary of all rich peoples are (in LPA): ")
print(avg_salary)