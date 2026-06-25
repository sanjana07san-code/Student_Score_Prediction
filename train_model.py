import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Load Dataset
data = pd.read_csv("student_scores.csv")

# Input Features
X = data[[
    "StudyHours",
    "Attendance",
    "PreviousScore",
    "Assignments",
    "SleepHours"
]]

# Target Variable
y = data["Score"]

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = mse ** 0.5
r2 = r2_score(y_test, predictions)

# Print Results
print("=" * 50)
print("Student Score Prediction Model")
print("=" * 50)

print(f"Mean Absolute Error : {mae:.2f}")
print(f"Mean Squared Error  : {mse:.2f}")
print(f"Root Mean Squared Error : {rmse:.2f}")
print(f"R2 Score : {r2:.4f}")

# Save Model
joblib.dump(model, "model.pkl")

print("\nModel trained successfully.")
print("model.pkl has been saved.")