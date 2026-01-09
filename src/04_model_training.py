import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import pickle

df = pd.read_csv("../data/loan_data.csv")

X = df[["income", "loan_amount", "credit_score"]]
y = df["default"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LogisticRegression()
model.fit(X_train, y_train)

with open("../models/logistic_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Logistic Regression Model Trained & Saved")
