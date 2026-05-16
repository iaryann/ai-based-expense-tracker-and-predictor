from sklearn.linear_model import LinearRegression
import numpy as np

# Take input from user
expenses = []

print("Enter expenses for 6 months:")

months_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

for m in months_names:
    value = float(input(f"{m}: ₹"))
    expenses.append(value)

# Convert to numpy array
months = np.array([1, 2, 3, 4, 5, 6]).reshape(-1, 1)
expenses = np.array(expenses)

# Train model
model = LinearRegression()
model.fit(months, expenses)

# Predict for next month (7th)
prediction = model.predict([[7]])

print(f"\n📊 Predicted expense for next month (July): ₹{prediction[0]:.2f}")