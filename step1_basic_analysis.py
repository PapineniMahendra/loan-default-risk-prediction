import pandas as pd

data = {
    "income": [30000, 15000, 50000, 28000, 42000],
    "loan_amount": [200000, 500000, 100000, 300000, 150000],
    "credit_score": [720, 580, 750, 600, 690],
    "default": [0, 1, 0, 1, 0]
}

df = pd.DataFrame(data)

print("Customer Loan Data:")
print(df)

print("\nDefault Column:")
print(df["default"])

default_rate = df["default"].mean()
print("\nDefault Rate:", default_rate)

print("\nAverage income of defaulters:")
print(df[df["default"] == 1]["income"].mean())

print("\nAverage income of non-defaulters:")
print(df[df["default"] == 0]["income"].mean())
