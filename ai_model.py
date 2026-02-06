import pandas as pd
from sklearn.linear_model import LogisticRegression

# Load test execution data
data = pd.read_csv("test_data.csv")

# Features
X = data[["Failures", "LastResult"]]

# Labels: High Risk if failures > 2
y = [1 if f > 2 else 0 for f in data["Failures"]]

# Train ML model
model = LogisticRegression()
model.fit(X, y)

# Predict risk
data["Risk"] = model.predict(X)

print("Test Case Risk Prediction:")
print(data[["TestCaseID", "Risk"]])

print("\n1 = High Risk, 0 = Low Risk")
