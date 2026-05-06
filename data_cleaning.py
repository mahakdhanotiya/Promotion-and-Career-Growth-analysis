import pandas as pd
df = pd.read_csv('../data/employee_data.csv')
df.drop_duplicates(inplace=True)
df.fillna(method='ffill', inplace=True)
print(df.head())
