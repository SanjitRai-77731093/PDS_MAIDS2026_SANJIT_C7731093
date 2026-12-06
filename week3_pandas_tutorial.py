import pandas as pd
import seaborn as sns
df = sns.load_dataset('tips')
print(df.head())

#Task 1 – First Look at the Dataset
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.info())

#Task 2 – Selection & Indexing
print(df[['total_bill', 'tip', 'day', 'time']].head())
print(df.iloc[0])
print(df.iloc[10:20])
print(df.loc[0:5, ['total_bill', 'tip']])

#Mini-task:3
#Select the last 5 rows
print(df.tail(5))
#Select rows 20 to 30 and columns total_bill and size
print(df.loc[20:30, ['total_bill', 'size']])

#Task 4 – Filtering & Querying
print(df[df['day'] == 'Sun'])
print(df[(df['day'] == 'Sun') & (df['total_bill'] > 20)])

print(df.query("day == 'Sun' and total_bill > 20"))

#Mini-task:
#Find all Dinner records where total_bill > 25
dinner = df[(df['time'] == 'Dinner') & (df['total_bill'] > 25)]
print(dinner)
# Count how many rows match
print(len(dinner))

#Part 5 – Summary & Group Insights
print(df.describe())
print(df.groupby('day')['tip'].mean())
print(df.groupby('sex')[['total_bill', 'tip']].mean())

