#!/usr/bin/env python
"""Test with properly formatted data using the API's logic"""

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

print('Testing REJECTION Scenarios (with proper one-hot encoding)')
print('='*70)

test_cases = [
    {
        'name': 'EXTREME 1: Income $1k, Loan $500k',
        'data': {
            'gender': 'Male',
            'married': 'Yes',
            'dependents': '0',
            'education': 'Graduate',
            'employment_status': 'Salaried',
            'applicant_income': 1000,
            'coapplicant_income': 0,
            'loan_amount': 500,
            'loan_term': 360,
            'credit_history': 1,
            'property_area': 'Urban',
            'age': 35
        }
    },
    {
        'name': 'EXTREME 2: Income $5k, Loan $1000k',
        'data': {
            'gender': 'Male',
            'married': 'Yes',
            'dependents': '0',
            'education': 'Graduate',
            'employment_status': 'Salaried',
            'applicant_income': 5000,
            'coapplicant_income': 0,
            'loan_amount': 1000,
            'loan_term': 360,
            'credit_history': 1,
            'property_area': 'Urban',
            'age': 35
        }
    },
    {
        'name': 'APPROVED: Income $50k, Loan $100k, Good Credit',
        'data': {
            'gender': 'Male',
            'married': 'Yes',
            'dependents': '0',
            'education': 'Graduate',
            'employment_status': 'Salaried',
            'applicant_income': 50000,
            'coapplicant_income': 5000,
            'loan_amount': 100,
            'loan_term': 360,
            'credit_history': 1,
            'property_area': 'Urban',
            'age': 45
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
    
    print(f"{case['name']}")
    print(f"  Income: ${data['applicant_income']:,} + ${data['coapplicant_income']:,}")
    print(f"  Loan: ${data['loan_amount']:,}k | Credit: {'Good' if data['credit_history'] == 1 else 'Poor'}")
    print(f"  Result: {status} ({conf:.1%})")
    print()
