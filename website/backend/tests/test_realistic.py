#!/usr/bin/env python
"""Test with realistic values from the actual dataset"""

import sys
sys.path.insert(0, '.')

from api import encode_categorical
from model import LoanPredictor
from preprocessing import DataPreprocessor
from config import DATASET_PATH
import pandas as pd

predictor = LoanPredictor()
preprocessor = DataPreprocessor()
df = preprocessor.load_and_preprocess(DATASET_PATH)
predictor.get_feature_names(df)

print('Testing with REALISTIC Values (from actual dataset)')
print('='*70)
print('Dataset ranges:')
print(f'  Applicant Income: {df["Applicant_Income"].min():.0f} - {df["Applicant_Income"].max():.0f}')
print(f'  Loan Amount: {df["Loan_Amount"].min():.0f} - {df["Loan_Amount"].max():.0f}')
print()

test_cases = [
    {
        'name': 'CASE 1: High Income, Modest Loan (should APPROVE)',
        'data': {
            'gender': 'Male',
            'married': 'Yes',
            'dependents': '0',
            'education': 'Graduate',
            'employment_status': 'Salaried',
            'applicant_income': 80000,
            'coapplicant_income': 10000,
            'loan_amount': 150000,
            'loan_term': 360,
            'credit_history': 1,
            'property_area': 'Urban',
            'age': 42
        }
    },
    {
        'name': 'CASE 2: Low Income, High Loan (should REJECT)',
        'data': {
            'gender': 'Male',
            'married': 'No',
            'dependents': '3',
            'education': 'Not Graduate',
            'employment_status': 'Unemployed',
            'applicant_income': 20000,
            'coapplicant_income': 0,
            'loan_amount': 200000,
            'loan_term': 60,
            'credit_history': 0,
            'property_area': 'Rural',
            'age': 25
        }
    },
    {
        'name': 'CASE 3: Medium Loan/Income Ratio',
        'data': {
            'gender': 'Female',
            'married': 'Yes',
            'dependents': '1',
            'education': 'Graduate',
            'employment_status': 'Salaried',
            'applicant_income': 50000,
            'coapplicant_income': 5000,
            'loan_amount': 120000,
            'loan_term': 180,
            'credit_history': 1,
            'property_area': 'Semiurban',
            'age': 38
        }
    }
]

for case in test_cases:
    data = case['data']
    
    # Encode like the API does
    input_dict = {
        'Gender': encode_categorical('gender', data['gender']),
        'Married': encode_categorical('married', data['married']),
        'Dependents': int(data['dependents']) if data['dependents'] != '3+' else 3,
        'Education': encode_categorical('education', data['education']),
        'Employment_Status': encode_categorical('employment_status', data['employment_status']),
        'Applicant_Income': float(data['applicant_income']),
        'Coapplicant_Income': float(data['coapplicant_income']),
        'Loan_Amount': float(data['loan_amount']),
        'Loan_Term': int(data['loan_term']),
        'Credit_History': int(data['credit_history']),
        'Property_Area': encode_categorical('property_area', data['property_area']),
        'Age': int(data['age'])
    }
    
    df_test = pd.DataFrame([input_dict])
    pred, conf = predictor.predict(df_test)
    status = '✅ APPROVED' if pred == 1 else '❌ REJECTED'
    
    ratio = data['loan_amount'] / (data['applicant_income'] + data['coapplicant_income'])
    
    print(f"{case['name']}")
    print(f"  Loan-to-Income Ratio: {ratio:.2f}x")
    print(f"  Result: {status} ({conf:.1%})")
    print()
