import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Load dataset
df = pd.read_csv("data.csv")

# Features and target
X = df[["age", "salary"]]
y = df["purchased"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Train Random Forest
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Accuracy
print("\n🎯 Random Forest Accuracy:", accuracy_score(y_test, y_pred))

# Classification report
print("\n📋 Classification Report:")
print(classification_report(y_test, y_pred))

# Save model
joblib.dump(model, "random_forest_model.pkl")
print("Saved random_forest_model.pkl")
