
# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Machine Learning libraries
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier

# Evaluation metrics
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
    roc_curve,
    precision_recall_curve
)

# Task 1 – Load the Dataset
df = pd.read_csv("Financial_Transactions.csv")

print("Dataset Shape:", df.shape)
print(df.head())

# Task 2 – Explore the Dataset
print("\nDataset Information:")
print(df.info())
print("\nMissing Values:")
print(df.isnull().sum())

print("\nFraud Transaction Counts:")
print(df["isFraud"].value_counts())

# Task 3 – Visualise Fraud and Genuine Transactions
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="isFraud")
plt.title("Fraud vs Genuine Transactions")
plt.xlabel("Transaction Type (0 = Genuine, 1 = Fraud)")
plt.ylabel("Number of Transactions")
plt.show()

# Task 4 – Prepare Features and Target
# Exclude balance columns and customer IDs
X = df[["step", "type", "amount", "Amount Category"]]
y = df["isFraud"]

# Define numerical and categorical columns
numeric_features = ["step", "amount"]
categorical_features = ["type", "Amount Category"]

# Task 5 – Handle Missing Values and Encode Categories
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median"))
])

categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])

# Task 6 – Split the Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)

# Task 7 – Train the Random Forest Model
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=200,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    ))
])

model.fit(X_train, y_train)

print("\nModel Training Completed!")

# Task 8 – Make Predictions
predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)[:, 1]

# Task 9 – Evaluate Model Performance
accuracy = accuracy_score(y_test, predictions)
precision = precision_score(y_test, predictions, zero_division=0)
recall = recall_score(y_test, predictions, zero_division=0)
f1 = f1_score(y_test, predictions, zero_division=0)
roc_auc = roc_auc_score(y_test, probabilities)
pr_auc = average_precision_score(y_test, probabilities)

print("\nModel Performance")
print("-------------------------")
print("Accuracy:", round(accuracy, 4))
print("Precision:", round(precision, 4))
print("Recall:", round(recall, 4))
print("F1 Score:", round(f1, 4))
print("ROC-AUC Score:", round(roc_auc, 4))
print("PR-AUC Score:", round(pr_auc, 4))

print("\nClassification Report:")
print(classification_report(
    y_test, predictions,
    target_names=["Genuine", "Fraud"],
    zero_division=0
))

# Task 10 – Confusion Matrix
cm = confusion_matrix(y_test, predictions)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Genuine", "Fraud"]
)

disp.plot(cmap="Blues")
plt.title("Confusion Matrix")
plt.show()

# Task 11 – ROC Curve
fpr, tpr, thresholds = roc_curve(y_test, probabilities)

plt.figure(figsize=(7, 5))
plt.plot(fpr, tpr, label=f"Random Forest (AUC = {roc_auc:.3f})")
plt.plot([0, 1], [0, 1], linestyle="--")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve")
plt.legend()
plt.show()

# Task 12 – Precision-Recall Curve
precision_values, recall_values, thresholds = precision_recall_curve(
    y_test, probabilities
)

plt.figure(figsize=(7, 5))
plt.plot(recall_values, precision_values)
plt.xlabel("Recall")
plt.ylabel("Precision")
plt.title("Precision-Recall Curve")
plt.show()

# Task 13 – Feature Importance
classifier = model.named_steps["classifier"]
feature_names = model.named_steps[
    "preprocessor"
].get_feature_names_out()

importance = pd.DataFrame({
    "Feature": feature_names,
    "Importance": classifier.feature_importances_
})

importance = importance.sort_values(
    by="Importance", ascending=False
).head(15)

plt.figure(figsize=(9, 6))
sns.barplot(data=importance, x="Importance", y="Feature")
plt.title("Top 15 Important Features")
plt.xlabel("Importance")
plt.ylabel("Feature")
plt.tight_layout()
plt.show()
