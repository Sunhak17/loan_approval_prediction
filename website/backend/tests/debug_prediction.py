#!/usr/bin/env python
"""Debug output format issue"""

import sys
sys.path.insert(0, '.')

from model import LoanPredictor
from preprocessing import DataPreprocessor
from config import DATASET_PATH
import pandas as pd

predictor = LoanPredictor()
preprocessor = DataPreprocessor()
df = preprocessor.load_and_preprocess(DATASET_PATH)
predictor.get_feature_names(df)

print('Model expects these features:')
print(predictor.feature_names)
print()

# Test with valid numeric data for Employment_Status and Property_Area
test_data = {
    'Gender': 1,  # Male
    'Married': 1,  # Yes
    'Dependents': 0,
    'Education': 1,  # Graduate
    'Employment_Status': 1,  # Salaried (needs one-hot encoding)
    'Applicant_Income': 5000,
    'Coapplicant_Income': 0,
    'Loan_Amount': 100,
    'Loan_Term': 360,
    'Credit_History': 1,
    'Property_Area': 1,  # Urban (needs one-hot encoding)
    'Age': 35
}

df_test = pd.DataFrame([test_data])
print('Input DataFrame columns:', list(df_test.columns))
print()

pred, conf = predictor.predict(df_test)
print(f'Prediction: {pred} (1=APPROVED, 0=REJECTED)')
print(f'Confidence: {conf:.4f}')
print(f'Status: {"APPROVED" if pred == 1 else "REJECTED"}')
