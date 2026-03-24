import pandas as pd 
df_customers = pd.DataFrame({
    "cus_id" : [1,2,3],
    "cus_Name" : ["Ram","Shyam","Rohit"]
})
df_orders = pd.DataFrame({
    "cus_id" : [1,2,4],
    "Order_amnt" : [234,34,42]
})
merdf = pd.merge(df_customers,df_orders,on='cus_id',how='inner')
print(merdf)
merdf = pd.merge(df_customers,df_orders,on='cus_id',how='outer')
print(merdf)
merdf = pd.merge(df_customers,df_orders,on='cus_id',how='left')
print(merdf)
merdf = pd.merge(df_customers,df_orders,on='cus_id',how='right')
print(merdf)
# merdf = pd.merge(df_customers,df_orders,on='cus_id',how='cross')
# print(merdf)
