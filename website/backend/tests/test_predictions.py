#!/usr/bin/env python
"""Test different scenarios to find what causes rejection"""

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

print('Testing What Gets REJECTED')
print('='*70)

test_cases = [
    {
        'name': 'CASE 1: No Credit History (should reject)',
        'data': {'Gender': 1, 'Married': 1, 'Dependents': 0,
                'Education': 1, 'Employment_Status': 1,
                'Applicant_Income': 5000, 'Coapplicant_Income': 0,
                'Loan_Amount': 146, 'Loan_Term': 360,
                'Credit_History': 0, 'Property_Area': 1, 'Age': 35}
    },
    {
        'name': 'CASE 2: Very High Loan/Income Ratio',
        'data': {'Gender': 1, 'Married': 1, 'Dependents': 0,
                'Education': 1, 'Employment_Status': 1,
                'Applicant_Income': 1000, 'Coapplicant_Income': 0,
                'Loan_Amount': 500, 'Loan_Term': 360,
                'Credit_History': 1, 'Property_Area': 1, 'Age': 35}
    },
    {
        'name': 'CASE 3: Unemployed + No Credit',
        'data': {'Gender': 1, 'Married': 0, 'Dependents': 2,
                'Education': 0, 'Employment_Status': 0,
                'Applicant_Income': 2000, 'Coapplicant_Income': 0,
                'Loan_Amount': 200, 'Loan_Term': 60,
                'Credit_History': 0, 'Property_Area': 0, 'Age': 25}
    },
    {
        'name': 'CASE 4: Rural + Low Income + No Credit',
        'data': {'Gender': 1, 'Married': 0, 'Dependents': 3,
                'Education': 0, 'Employment_Status': 0,
                'Applicant_Income': 1000, 'Coapplicant_Income': 0,
                'Loan_Amount': 300, 'Loan_Term': 12,
                'Credit_History': 0, 'Property_Area': 0, 'Age': 22}
    },
    {
        'name': 'CASE 5: Extreme - Very Low Income, Very High Loan',
        'data': {'Gender': 1, 'Married': 0, 'Dependents': 3,
                'Education': 0, 'Employment_Status': 0,
                'Applicant_Income': 500, 'Coapplicant_Income': 0,
                'Loan_Amount': 500, 'Loan_Term': 12,
                'Credit_History': 0, 'Property_Area': 0, 'Age': 20}
    }
]

for case in test_cases:
    df_test = pd.DataFrame([case['data']])
    pred, conf = predictor.predict(df_test)
    status = '✅ APPROVED' if pred == 1 else '❌ REJECTED'
    print(f"{case['name']}")
    print(f"  Result: {status} ({conf:.2%})")
    print()
