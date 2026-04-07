#!/usr/bin/env python
"""Find the exact loan/income ratio that causes rejection"""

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

print('Finding REJECTION Threshold (Loan-to-Income Ratio)')
print('='*70)

# Keep income fixed, vary loan amount
income = 5000
print(f'Fixed Income: ${income:,}')
print()

loan_amounts = [100, 150, 200, 250, 300, 350, 400, 450, 500]

for loan in loan_amounts:
    ratio = loan / income
    test_data = {
        'Gender': 1, 'Married': 1, 'Dependents': 0,
        'Education': 1, 'Employment_Status': 1,
        'Applicant_Income': income, 'Coapplicant_Income': 0,
        'Loan_Amount': loan, 'Loan_Term': 360,
        'Credit_History': 1, 'Property_Area': 1, 'Age': 35
    }
    
    df_test = pd.DataFrame([test_data])
    pred, conf = predictor.predict(df_test)
    status = '✅' if pred == 1 else '❌'
    
    print(f'Loan: ${loan}k | Ratio: {ratio:.2f}x | {status} ({conf:.1%})')

print()
print('Finding rejection threshold with lower income:')
print('='*70)

income = 2000
print(f'Fixed Income: ${income:,}')
print()

for loan in [100, 150, 200, 250, 300, 350, 400, 450, 500]:
    ratio = loan / income
    test_data = {
        'Gender': 1, 'Married': 1, 'Dependents': 0,
        'Education': 1, 'Employment_Status': 1,
        'Applicant_Income': income, 'Coapplicant_Income': 0,
        'Loan_Amount': loan, 'Loan_Term': 360,
        'Credit_History': 1, 'Property_Area': 1, 'Age': 35
    }
    
    df_test = pd.DataFrame([test_data])
    pred, conf = predictor.predict(df_test)
    status = '✅' if pred == 1 else '❌'
    
    print(f'Loan: ${loan}k | Ratio: {ratio:.2f}x | {status} ({conf:.1%})')
