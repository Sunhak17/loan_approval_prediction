"""
Data Service - Handles data preprocessing and feature engineering
Moved from: preprocessing.py
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from typing import Dict, Tuple
import warnings
warnings.filterwarnings('ignore')


class DataPreprocessor:
    """Handles all data preprocessing operations"""
    
    def __init__(self):
        self.encoders = {}
        self.numeric_cols = None
        self.categorical_cols = None
    
    def load_and_preprocess(self, filepath: str) -> pd.DataFrame:
        """Load and preprocess data"""
        df = pd.read_csv(filepath, encoding='latin1')
        
        # Identify column types
        self.numeric_cols = df.select_dtypes(include=[np.number]).columns
        self.categorical_cols = df.select_dtypes(include=['object']).columns.difference(
            ['Loan_ID', 'Loan_Status']
        )
        
        # Fill missing values
        self._fill_missing_values(df)
        
        # Encode categorical variables
        self._encode_categorical(df)
        
        return df
    
    def _fill_missing_values(self, df: pd.DataFrame) -> None:
        """Fill missing values with median (numeric) or mode (categorical)"""
        # Numeric columns - fill with median
        for col in self.numeric_cols:
            df[col].fillna(df[col].median(), inplace=True)
        
        # Categorical columns - fill with mode
        for col in self.categorical_cols:
            if col in df.columns:
                df[col].fillna(df[col].mode()[0], inplace=True)
    
    def _encode_categorical(self, df: pd.DataFrame) -> None:
        """Encode categorical variables"""
        for col in self.categorical_cols:
            if col in df.columns:
                if df[col].nunique() == 2:
                    # Binary encoding
                    le = LabelEncoder()
                    df[col] = le.fit_transform(df[col])
                    self.encoders[col] = le
                else:
                    # One-hot encoding for >2 categories
                    df = pd.get_dummies(df, columns=[col], prefix=col, drop_first=True)
    
    def preprocess_input(self, input_dict: Dict) -> pd.DataFrame:
        """Preprocess user input for prediction"""
        df_input = pd.DataFrame([input_dict])
        
        # Encode categorical variables
        for col in ['Gender', 'Married', 'Dependents', 'Education', 'Self_Employed', 'Property_Area']:
            if col in df_input.columns and col in self.encoders:
                try:
                    df_input[col] = self.encoders[col].transform(df_input[col])
                except:
                    pass
        
        return df_input
    
    def get_feature_stats(self, df: pd.DataFrame) -> Dict:
        """Get statistics for available features"""
        stats = {
            'applicant_income': {
                'min': int(df['Applicant_Income'].min()),
                'max': int(df['Applicant_Income'].max()),
                'mean': int(df['Applicant_Income'].mean()),
                'median': int(df['Applicant_Income'].median())
            },
            'coapplicant_income': {
                'min': int(df['Coapplicant_Income'].min()),
                'max': int(df['Coapplicant_Income'].max()),
                'mean': int(df['Coapplicant_Income'].mean()),
                'median': int(df['Coapplicant_Income'].median())
            },
            'loan_amount': {
                'min': int(df['Loan_Amount'].min()),
                'max': int(df['Loan_Amount'].max()),
                'mean': int(df['Loan_Amount'].mean()),
                'median': int(df['Loan_Amount'].median())
            },
            'age': {
                'min': int(df['Age'].min()),
                'max': int(df['Age'].max()),
                'mean': int(df['Age'].mean()),
                'median': int(df['Age'].median())
            }
        }
        return stats
