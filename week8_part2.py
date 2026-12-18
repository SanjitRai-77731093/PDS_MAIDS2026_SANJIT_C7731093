import pandas as pd
import matplotlib.pyplot as plt

# Task 1 – Create Dataset
# Create a dataset representing study hours and exam scores.
data = {
    "Hours_Studied": [1,2,3,4,5,6,7,8,9,10],
    "Exam_Score": [40,42,50,55,60,65,70,75,85,90]
}
df = pd.DataFrame(data)
print(df)

# Task 2 – Visualise the Data
# Plot the relationship.
plt.scatter(df["Hours_Studied"], df["Exam_Score"])
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.title("Study Hours vs Exam Score")
plt.show()
# Task 3 – Prepare Training Data
X = df[["Hours_Studied"]]
y = df["Exam_Score"]

# Task 4 – Split the Dataset
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Task 5 – Train the Model
from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train, y_train)

# Task 6 – Make Predictions
predictions = model.predict(X_test)
print(predictions)

# Task 7 – Evaluate the Model
from sklearn.metrics import mean_squared_error, r2_score
mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)
print("Mean Squared Error:", mse)
print("R² Score:", r2)

# Task 8 – Visualise the Regression Line
plt.scatter(X, y)
plt.plot(X, model.predict(X), color="red")
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.show()

# Task 9 – Make a Prediction
# Predict the exam score for a student who studies 7.5 hours.
print(model.predict([[7.5]]))