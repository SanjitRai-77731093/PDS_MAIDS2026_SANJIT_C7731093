import pandas as pd
import seaborn as sns

# # TASK 2
iris = sns.load_dataset('iris')

# print (iris.head(20))

# #TASK 3
# print (iris.shape)
# print (iris.columns)
# print (iris.dtypes)
# # print (iris.info())
# # OR
# iris.info()

# # TASK 4
# print(iris.iloc[0])

# print(iris.iloc[10:20])

# print(iris[['sepal_length', 'petal_length']])

# # TASK 6

# print(iris.isna().sum())