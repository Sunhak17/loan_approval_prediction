"""
Model Service - Handles model loading and predictions
Moved from: model.py
"""

import joblib
import pandas as pd
import numpy as np
from typing import Tuple, Dict
from config import MODEL_PATH, SCALER_PATH, DATASET_PATH, HF_REPO_ID, USE_HUGGINGFACE, HF_MODEL_FILE, HF_SCALER_FILE
from huggingface_hub import hf_hub_download
import tempfile
import os
import warnings
warnings.filterwarnings('ignore')

# Reverse mappings for decoding numeric values back to strings
DECODE_MAPPINGS = {
    'Employment_Status': {0: 'Unemployed', 1: 'Salaried', 2: 'Self-Employed'},
    'Property_Area': {0: 'Rural', 1: 'Urban', 2: 'Semiurban'}
}


class LoanPredictor:
    """Handles model loading and predictions"""
    
    def __init__(self):
        self.model = None
        self.scaler = None
        self.feature_names = None
        self.load_model()
    
    def load_model(self) -> bool:
        """Load model and scaler from HuggingFace or local storage"""
        try:
            if USE_HUGGINGFACE:
                # Download from HuggingFace Hub
                print("📥 Loading model from HuggingFace Hub...")
                model_path = hf_hub_download(
                    repo_id=HF_REPO_ID,
                    filename=HF_MODEL_FILE,
                    cache_dir=tempfile.gettempdir()
                )
                scaler_path = hf_hub_download(
                    repo_id=HF_REPO_ID,
                    filename=HF_SCALER_FILE,
                    cache_dir=tempfile.gettempdir()
                )
                self.model = joblib.load(model_path)
                self.scaler = joblib.load(scaler_path)
                print("✓ Model loaded successfully from HuggingFace")
            else:
                # Load from local storage (fallback)
                print("📂 Loading model from local storage...")
                self.model = joblib.load(MODEL_PATH)
                self.scaler = joblib.load(SCALER_PATH)
                print("✓ Model loaded successfully from local storage")
            
            # Debug: Print scaler's expected features
            if hasattr(self.scaler, 'feature_names_in_'):
                print(f"[DEBUG] Scaler expects features: {self.scaler.feature_names_in_}")
            if hasattr(self.model, 'feature_names_in_'):
                print(f"[DEBUG] Model expects features: {self.model.feature_names_in_}")
            
            return True
        except Exception as e:
            raise Exception(f"Error loading model: {str(e)}")
    
    def get_feature_names(self, df: pd.DataFrame) -> list:
        """Get feature names from dataframe - in correct order for model"""
        # This MUST match the exact order used during model training with StandardScaler
        self.feature_names = [
            'Gender', 'Married', 'Dependents', 'Education', 'Employment_Status',
            'Applicant_Income', 'Coapplicant_Income', 'Loan_Amount', 'Loan_Term', 
            'Credit_History', 'Property_Area', 'Age'
        ]
        return self.feature_names
    
    def predict(self, input_data: pd.DataFrame) -> Tuple[int, float]:
        """
        Make prediction on input data
        
        Returns:
            Tuple: (prediction, confidence_probability)
        """
        if self.model is None or self.scaler is None:
            raise Exception("Model not loaded. Please load model first.")
        
        input_data = input_data.copy()
        
        # Ensure all required columns exist in the EXACT order the scaler expects
        output_data = pd.DataFrame()
        
        for col in self.feature_names:
            if col in input_data.columns:
                output_data[col] = input_data[col]
            else:
                output_data[col] = 0
        
        # Double-check column order matches exactly
        output_data = output_data[self.feature_names]
        
        print(f"[DEBUG] Final columns: {output_data.columns.tolist()}")
        print(f"[DEBUG] Final values: {output_data.values}")
        
        # Scale features
        input_scaled = self.scaler.transform(output_data)
        
        # Make prediction
        prediction = self.model.predict(input_scaled)[0]
        probabilities = self.model.predict_proba(input_scaled)[0]
        
        # Get confidence for predicted class
        confidence = probabilities[prediction]
        
        return prediction, confidence
        
        return prediction, confidence
    
    def predict_batch(self, input_data: pd.DataFrame) -> pd.DataFrame:
        """Make predictions for multiple records"""
        predictions = []
        confidences = []
        
        for idx, row in input_data.iterrows():
            pred, conf = self.predict(pd.DataFrame([row]))
            predictions.append(pred)
            confidences.append(conf)
        
        results = pd.DataFrame({
            'Prediction': predictions,
            'Confidence': confidences,
            'Status': ['Approved' if p == 1 else 'Rejected' for p in predictions]
        })
        
        return results
    
    def get_model_info(self) -> Dict:
        """Get model information"""
        return {
            'type': 'Logistic Regression',
            'status': 'Ready' if self.model and self.scaler else 'Not Loaded',
            'features': len(self.feature_names) if self.feature_names else 0,
            'model_file': MODEL_PATH,
            'scaler_file': SCALER_PATH
        }
