import pandas as pd
df = pd.read_csv("ecommerce_data_analyst_practice.csv")
df.head()
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
#display the first 10 rows of the DataFrame
print(df.head(10))
#find the numbers of rows and columns in the DataFrame
print(df.shape)
#display the column names of the DataFrame
print(df.columns)
#check the data types of each column in the DataFrame
print(df.dtypes)
#find the number of missing values in each column of the DataFrame
print(df.isnull().sum())
#find the numbers of duplicate rows in the DataFrame
print(df.duplicated().sum())
#generate descriptive statistics of the DataFrame
print(df.describe())
#find the numbers of customers in the DataFrame
print(df['customer_id'].nunique())
#convert the header names of the DataFrame to lowercase AND replace spaces with underscores
df.columns = df.columns.str.lower().str.replace(' ', '_')
#find the number of products in the DataFrame
print(df['product_id'].nunique())
