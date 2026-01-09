import pandas as pd

df = pd.read_csv("../data/loan_data.csv")

print("Default Rate:", df["default"].mean())

print("\nAverage income of defaulters:")
print(df[df["default"] == 1]["income"].mean())

print("\nAverage income of non-defaulters:")
print(df[df["default"] == 0]["income"].mean())
