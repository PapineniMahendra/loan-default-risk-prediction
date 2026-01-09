import pickle
import pandas as pd

# Load trained model
with open("../models/logistic_model.pkl", "rb") as f:
    model = pickle.load(f)

# New customer data
new_customer = pd.DataFrame({
    "income": [35000],
    "loan_amount": [250000],
    "credit_score": [640]
})

# Predict
prediction = model.predict(new_customer)
probability = model.predict_proba(new_customer)

print("Prediction (0=Safe, 1=Risky):", prediction[0])
print("Default Probability:", probability[0][1])
