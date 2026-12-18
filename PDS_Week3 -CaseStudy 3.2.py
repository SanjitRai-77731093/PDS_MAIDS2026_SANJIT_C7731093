
import seaborn as sns
import ssl
import pandas as pd
ssl._create_default_https_context = ssl._create_unverified_context
df  = sns.load_dataset("tips")
print(df.head())

print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.info)

#Task2
print(df[['total_bill', 'tip', 'day', 'time']].head())
print(df.iloc[0])
print(df.iloc[10:20])
print(df.loc[0:5, ['total_bill', 'tip']])

print(df.iloc[239:])
print(df.loc[20:30, ['total_bill', 'size']])

#Task 4
print(df[df['day'] == 'Sun'])
print(df[(df['day'] == 'Sun') & (df['total_bill'] > 20)])

print(df.query("day == 'Sun' and total_bill > 20"))
print(df.query("time == 'dinner' and total_bill > 25"))
