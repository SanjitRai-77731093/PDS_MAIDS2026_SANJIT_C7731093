import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#Section B – Outlier Investigation
#Task:
salary = pd.DataFrame({
"Salary": [28000, 30000, 32000, 29000, 31000, 30500, 29500]
})
print("Mean:", salary["Salary"].mean())
print("Median:", salary["Salary"].median())
print("Standard Deviation:", salary["Salary"].std())
print("Skewness:", salary["Salary"].skew())

#Section C – Normal Distribution Application
# Scenario:
# Exam scores are normally distributed with:
# • Mean = 65
# • Std Dev = 8
# Tasks 1
# Generate 1000 exam scores
mu = 65
sigma = 8
scores = np.random.normal(mu, sigma, 1000)
print(scores)
#Task 2
# Plot histogram
plt.figure(figsize=(8, 5))

plt.hist(scores, bins=30, color='skyblue',
         edgecolor='black', alpha=0.7)

plt.title('Distribution of Exam Scores')
plt.xlabel('Exam Scores')
plt.ylabel('Number of Students')

plt.grid(axis='y')
plt.show()

#Task 3
#Calculate percentage of students scoring above 80
above_80 = np.sum(scores > 80)

percentage_above_80 = (above_80 / 1000) * 100

print("Students scoring above 80:", above_80)
print("Percentage above 80:", percentage_above_80, "%")

#Calculate percentage of students scoring below 50
below_50 = np.sum(scores < 50)

percentage_below_50 = (below_50 / 1000) * 100

print("Students scoring below 50:", below_50)
print("Percentage below 50:", percentage_below_50, "%")
