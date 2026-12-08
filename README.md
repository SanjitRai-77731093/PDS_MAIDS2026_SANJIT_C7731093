# Mobile Money Fraud Detection Using Machine Learning

## Project Overview

The project demonstrates how machine learning techniques can be utilised for fraud prediction in mobile money transactions. Specifically, it focuses on how transactions can be categorised into fraud and genuine using Random Forest Classifier.

Data preprocessing, classification techniques, performance metrics and visualisations were utilised to provide a practical solution to fraud in mobile money transactions.

## Dataset Description

The dataset represents mobile money transactions, including the following transaction types:

- CASH-IN
- CASH-OUT
- DEBIT
- PAYMENT
- TRANSFER

The dataset contains information about transaction amounts, transaction types, account balances and fraud labels.

### Dataset Information

| Description | Value |
|---|---|
| Dataset name | Financial_Transactions.csv |
| Total records | 24,192 |
| Total columns | 11 |
| Target variable | isFraud |
| Genuine transactions | 15,979 |
| Fraudulent transactions | 8,213 |

### Target Variable

- 0: Genuine transaction
- 1: Fraudulent transaction

## Technologies and Libraries

The following tools and Python libraries are used:

- Python
- Pandas: data manipulation and analysis
- NumPy: numerical operations
- Matplotlib: data visualisation
- Seaborn: statistical visualisation
- Scikit-learn: machine learning and model evaluation

## Project Methodology

The project follows these steps:

### 1. Data Loading

Load the financial transaction dataset using Pandas.

### 2. Exploratory Data Analysis

Explore the dataset to understand its structure, data types, missing values and the distribution of fraudulent and genuine transactions.

### 3. Data Preprocessing

- Handle missing values using SimpleImputer.
- Convert categorical variables using One-Hot Encoding.
- Exclude balance-related columns because fraudulent transactions have nullified balances in this dataset.
- Exclude customer identifiers from model training.

### 4. Feature Selection

The following features are selected for training:

- step
- type
- amount
- Amount Category

The target variable is `isFraud`.

### 5. Train-Test Split

The dataset is divided into:

- 80% training data
- 20% testing data

Stratified sampling is used to maintain the fraud and genuine transaction proportions in both sets.

### 6. Model Training

A Random Forest Classifier is trained to identify fraudulent transactions.

The model uses 200 decision trees and balanced class weights to help address differences in class distribution.

### 7. Model Evaluation

The model is evaluated using several performance metrics:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- PR-AUC

## Data Visualisation

The project includes the following charts:

1. **Fraud vs Genuine Transactions:** displays the distribution of fraudulent and genuine transactions.
2. **Confusion Matrix:** shows correct and incorrect model predictions.
3. **ROC Curve:** evaluates the model's ability to distinguish between fraud and genuine transactions.
4. **Precision-Recall Curve:** shows the relationship between precision and recall.
5. **Feature Importance:** identifies the most influential features used by the Random Forest model.

## Model Performance

The model's performance is evaluated using the following metrics:

| Metric | Purpose |
|---|---|
| Accuracy | Measures overall prediction correctness. |
| Precision | Measures how many predicted fraud cases are actually fraudulent. |
| Recall | Measures how many actual fraudulent transactions are detected. |
| F1-score | Balances precision and recall. |
| ROC-AUC | Measures the model's ability to distinguish between classes. |
| PR-AUC | Evaluates precision and recall across different classification thresholds. |

Recall is particularly important in fraud detection because missing fraudulent transactions can result in financial losses.

> **Note:** Actual performance scores should be added after running the model.

## Installation and Usage

### 1. Clone the Repository

```bash
git clone https://github.com/SanjitRai-77731093/PDS_MAIDS2026_SANJIT_C7731093.git
```

### 2. Open the Project Folder

```bash
cd PDS_MAIDS2026_SANJIT_C7731093
```

### 3. Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

### 4. Add the Dataset

Place `Financial_Transactions.csv` in the project directory.

### 5. Run the Project

Open the Python notebook in Jupyter Notebook or Google Colab and execute the cells.

## Project Structure

```text
Mobile-Money-Fraud-Detection/
|
|-- Financial_Transactions.csv
|-- fraud_detection.ipynb
|-- README.md
|-- requirements.txt
```

## Limitations

- The dataset is synthetic and may not represent every real-world financial transaction.
- The model uses selected transaction features rather than all available dataset columns.
- The model's predictions depend on the quality and characteristics of the training data.
- Further testing on different datasets is required before using the model in a real financial environment.

## Future Improvements

- Compare Random Forest with Logistic Regression and XGBoost.
- Experiment with different classification thresholds.
- Apply advanced techniques to handle class imbalance.
- Perform hyperparameter tuning to improve model performance.
- Test the model on additional financial transaction datasets.

## Conclusion

The machine learning approach has been explored for fraud detection in this project with particular emphasis on employing a Random Forest Classifier to determine genuine or fraudulent mobile money transactions.

Several data preprocessing, classification techniques, performance metrics and visualisations were explored and implemented in order to tackle fraud in mobile money transactions.
## Author

**Sanjit Rai**

GitHub: [https://github.com/SanjitRai-77731093](https://github.com/SanjitRai-77731093)
