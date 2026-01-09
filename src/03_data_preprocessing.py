import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("../data/loan_data.csv")

X = df[["income", "loan_amount", "credit_score"]]
y = df["default"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training and testing data prepared")
