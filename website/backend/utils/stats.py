"""
Statistics utilities - dataset analysis
Moved from: utils.py
"""

import pandas as pd
from typing import Dict
from config import DATASET_PATH


def load_dataset_stats() -> Dict:
    """Load and calculate dataset statistics"""
    df = pd.read_csv(DATASET_PATH, encoding='latin1')
    
    # Loan_Status is encoded: 1=Approved, 0=Rejected in cleaned data
    approved_count = int((df['Loan_Status'] == 1).sum())
    total = int(len(df))
    
    stats = {
        'total_applications': total,
        'approved': approved_count,
        'rejected': total - approved_count,
        'approval_rate': float(approved_count / total * 100),
        'avg_loan_amount': float(df['Loan_Amount'].mean() * 1000),
        'total_loan_amount': float(df['Loan_Amount'].sum() * 1000),
        'avg_income': float(df['Applicant_Income'].mean()),
        'avg_age': float(df['Age'].mean())
    }
    
    return stats
