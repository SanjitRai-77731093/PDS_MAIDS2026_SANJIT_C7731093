
import seaborn as sns
import ssl
import pandas as pd
ssl._create_default_https_context = ssl._create_unverified_context
df  = sns.load_dataset("titanic")
print(df.head())
#Task 1 Dataset Understanding
# 1. Print dataset shape
print(df.shape)

# 2. Print column names
print(df.columns)

# 3. Print first 5 rows
print(df.head())

# 4. Target variable
print("Target variable: survived")

#Task2 Data Quality & Missing Values

# 1. Check missing values
print(df.isna().sum())
# 2. Identify columns with missing values
print(df.columns[df.isna().any()])
# 3. Fill missing ages with median
df['age'] = df['age'].fillna(df['age'].median())
# Check again
print(df['age'].isna().sum())

#Task 3 Survival Rates by Category
# 1. Survival rate by sex
print(df.groupby('sex')['survived'].mean())

# 2. Survival rate by class
print(df.groupby('class')['survived'].mean())

# 3. Survival rate by embark town
print(df.groupby('embark_town')['survived'].mean())

#Task 4 Filtering & Queries

# 1. Female passengers in first class
female_first = df[(df['sex'] == 'female') & (df['class'] == 'First')]
print("Female passengers in first class:", len(female_first))

# 2. Survival rate of children (age < 16)
children = df[df['age'] < 16]
print("Children survival rate:", children['survived'].mean())

# 3. Survival rate of males in third class
male_third = df[(df['sex'] == 'male') & (df['class'] == 'Third')]
print("Male third class survival rate:", male_third['survived'].mean())

#Task 5 – Derived Column: Child vs Adult

# Create age_group column
df['age_group'] = df['age'].apply(
    lambda age: 'child' if age < 16 else 'adult'
)

# Survival rate by age group
print(df.groupby('age_group')['survived'].mean())

#Task 6 – Advanced Group Insight
summary = df.groupby(['class', 'sex']).agg(
    passenger_count=('survived', 'count'),
    survival_rate=('survived', 'mean')
)

# Sort by survival rate
summary = summary.sort_values(
    by='survival_rate', ascending=False
)

print(summary)

#Task 7 – Final Reporting Output
final_report = df.groupby(['sex', 'class']).agg(
    passenger_count=('survived', 'count'),
    survival_rate=('survived', 'mean')
).reset_index()

# Sort by survival rate
final_report = final_report.sort_values(
    by='survival_rate', ascending=False
)

print(final_report)

