import pandas as pd 
df_customers = pd.DataFrame({
    "cus_id" : [1,2,3],
    "cus_Name" : ["Ram","Shyam","Rohit"]
})
df_orders = pd.DataFrame({
    "cus_id" : [1,2,4],
    "Order_amnt" : [234,34,42]
})
concte = pd.concat([df_customers,df_orders], axis= 0 , ignore_index=True) 
print(concte)