import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib

# Load dataset
df = pd.read_csv("dataset/health_data.csv")

# Features and Target
X = df.drop("Risk", axis=1)
y = df["Risk"]

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Save model
joblib.dump(model, "model/health_model.pkl")

print("Model trained and saved successfully!")