import pandas as pd 
data = { 
    "Name" : ['khushal','chirag','vedant','abhinav','rohit','modi'],
    "Age"  : [19,20,18,18,19,20],
    "Salary" : [177,12,48,69,34,29]   #in LPA 
}
df = pd.DataFrame(data)
gp = df.groupby('Age')['Salary'].median ()
print(gp)