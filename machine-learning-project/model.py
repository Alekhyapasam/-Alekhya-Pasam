import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.preprocessing import StandardScaler
import joblib

# Load dataset
print("🔍 Loading dataset...")
df = pd.read_csv("data.csv")
print(df.head())

# Features and target
X = df[["age", "salary"]]
y = df["purchased"]

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.3, random_state=42)

print("\n📚 Training Logistic Regression model...")
model = LogisticRegression()
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)
print(f"\n🎯 Model Accuracy: {accuracy * 100:.2f}%")

# Classification report
print("\n📋 Classification Report:")
print(classification_report(y_test, y_pred))

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
print("\n📉 Confusion Matrix:")
print(cm)

# ---- Visualization: Confusion Matrix ----
plt.figure(figsize=(5,4))
plt.imshow(cm, cmap="Blues")
plt.title("Confusion Matrix")
plt.colorbar()
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.savefig("confusion_matrix.png")
plt.close()

# ---- Visualization: Decision Boundary ----
plt.figure(figsize=(6,4))
plt.scatter(X_scaled[:,0], X_scaled[:,1], c=y, cmap="bwr", edgecolor='k')
plt.title("Feature Scatter Plot (Scaled)")
plt.xlabel("Age (scaled)")
plt.ylabel("Salary (scaled)")
plt.colorbar(label="Purchased")
plt.savefig("scaled_feature_plot.png")
plt.close()

print("\n📊 Saved charts: confusion_matrix.png, scaled_feature_plot.png")

# Save model and scaler
joblib.dump(model, "ml_model.pkl")
joblib.dump(scaler, "scaler.pkl")
print("\n📁 Model saved as ml_model.pkl")
print("📁 Scaler saved as scaler.pkl")
