# Importing required libraries
import pandas as pd 
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error,mean_squared_error,root_mean_squared_error,r2_score

# reading dataset 
data = pd.read_csv("Student_Performance.csv")
X = data[["study_hours"]]
y = data["overall_score"]

# creating a model 
model = LinearRegression()

# feeding X and y in model 
model.fit(X,y)

#Prediction of existing values 
pred_scr = model.predict(X)

# Evaluating errors MAE,MSE,RMSE
mae = mean_absolute_error(y,pred_scr)
mse = mean_squared_error(y,pred_scr)
rmse = root_mean_squared_error(y,pred_scr)
r2 = r2_score(y,pred_scr)

# printing errors 
print(f"MAE : {mae}")
print(f"MSE : {mse}")
print(f"RMSE : {rmse}")
print(f"your model accuracy is {r2*100}%")

# Inputing new study hrs to predict scores
new_hrs = float(input("Enter your study hours"))

# Predicting by giving values not in given dataset 
new_scr = model.predict([[new_hrs]])

# Printing predicted value
print(f"Your predicted marks according to your study hrs {new_hrs} is {new_scr}")


