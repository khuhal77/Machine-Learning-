# Importing necessary libraries 
import numpy as np 
import pandas as pd

# Including the data 
df = pd.read_csv('employees.csv')
print(df.head())

# finding missing values 
print(df.isnull().sum())

                    # handling missing values

# droping gender coloumn
df.drop('Gender',axis=1,inplace=True)

# handling missing values 
df.dropna(subset=['First Name'],inplace=True)
df['Team'].fillna("Wait",inplace=True)

# Handling unreal salaries 
sal_mean = df['Salary'].mean() 
sal_std  = df['Salary'].std()
lb = sal_mean - (3*sal_std)
ub = sal_mean + (3*sal_std)

# Removing rows with unreal salaries
df = df[(df['Salary'] >= lb) & (df['Salary'] <= ub)]

# Saving Cleaned files 
df.to_csv('Cleaned_Employee_Data.csv', index = False)

