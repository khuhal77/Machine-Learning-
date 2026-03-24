from sklearn.preprocessing import LabelEncoder 
import pandas as pd 
ds = pd.read_csv('gadget_sales.csv')
ds_label = ds.copy()
le = LabelEncoder()
ds_label['Size_enc'] = le.fit_transform(ds_label['Size'])
ds_label['Category_enc'] = le.fit_transform(ds_label['Category'])

print('\nLabel Encoded Data')
print(ds_label[['Size','Size_enc','Category','Catergory_enc']])