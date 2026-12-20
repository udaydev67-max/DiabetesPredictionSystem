import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

# ==========================================
# Load Dataset
# ==========================================

print("Loading Diabetes Dataset...\n")

data = pd.read_csv("diabetes.csv")

print("First 5 Rows of Dataset:\n")
print(data.head())

# ==========================================
# Data Preprocessing
# Replace impossible 0 values with median
# ==========================================

columns = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI"
]

for col in columns:
    data[col] = data[col].replace(0, pd.NA)
    data[col] = data[col].fillna(data[col].median())

print("\nData preprocessing completed successfully!")

# ==========================================
# Features and Target
# ==========================================

X = data.drop("Outcome", axis=1)
y = data["Outcome"]

# ==========================================
# Split Dataset
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nDataset Split Successfully")
print("Training Samples :", len(X_train))
print("Testing Samples  :", len(X_test))

# ==========================================
# Create Random Forest Model
# ==========================================

model = RandomForestClassifier(
    n_estimators=200,
    max_depth=8,
    random_state=42
)

print("\nTraining Model...")

model.fit(X_train, y_train)

print("Model Training Completed!")

# ==========================================
# Make Predictions
# ==========================================

predictions = model.predict(X_test)

# ==========================================
# Model Accuracy
# ==========================================

accuracy = accuracy_score(y_test, predictions)

print("\n===================================")
print("MODEL ACCURACY")
print("===================================")

print(f"{accuracy * 100:.2f}%")

# ==========================================
# Confusion Matrix
# ==========================================

print("\n===================================")
print("CONFUSION MATRIX")
print("===================================")

cm = confusion_matrix(y_test, predictions)

print(cm)

# ==========================================
# Classification Report
# ==========================================

print("\n===================================")
print("CLASSIFICATION REPORT")
print("===================================")

print(classification_report(y_test, predictions))

# ==========================================
# Feature Importance
# ==========================================

feature_importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
)

print("\n===================================")
print("FEATURE IMPORTANCE")
print("===================================")

print(feature_importance)

# ==========================================
# Save Model
# ==========================================

joblib.dump(model, "model.pkl")
joblib.dump(accuracy, "accuracy.pkl")

print("\n===================================")
print("FILES SAVED SUCCESSFULLY")
print("===================================")

print("✔ model.pkl")
print("✔ accuracy.pkl")

print("\nProject is Ready!")