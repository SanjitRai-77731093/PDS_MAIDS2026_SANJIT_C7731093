import pandas as pd
import numpy as np
import pickle

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Load dataset
data = pd.read_csv("data/AirQualityUCI.csv", sep=";", decimal=",")
data = data.dropna(how="all")
data = data.loc[:, ~data.columns.str.startswith("Unnamed")]

# 2. Select features and target
features = [
    "PT08.S1(CO)",
    "PT08.S2(NMHC)",
    "PT08.S3(NOx)",
    "PT08.S4(NO2)",
    "PT08.S5(O3)",
    "T", "RH", "AH"
]
target = "CO(GT)"

data[features + [target]] = data[features + [target]].replace(-200, np.nan)
data = data.dropna(subset=[target])

X = data[features]
y = data[target]

# 3. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Create Linear Regression model
model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
    ("regressor", LinearRegression())
])

# 5. Train model
model.fit(X_train, y_train)

# 6. Make predictions
predictions = model.predict(X_test)

# 7. Evaluate model
print("MAE:", mean_absolute_error(y_test, predictions))
print("RMSE:", np.sqrt(mean_squared_error(y_test, predictions)))
print("R2 Score:", r2_score(y_test, predictions))

# 8. Serialize model using Pickle
with open("air_quality_lr_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model saved successfully!")

# 9. Load serialized model
with open("air_quality_lr_model.pkl", "rb") as file:
    loaded_model = pickle.load(file)

# 10. Test prediction
sample = X_test.iloc[[0]]
result = loaded_model.predict(sample)

print("Predicted CO concentration:", result[0])