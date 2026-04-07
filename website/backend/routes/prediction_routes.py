"""
Prediction Routes
Endpoints: /api/predict, /api/predict-batch
"""

from flask import Blueprint, request, jsonify
import pandas as pd
import numpy as np
from services import LoanPredictor, DataPreprocessor
from utils import encode_categorical
from config import DATASET_PATH

prediction_bp = Blueprint('prediction', __name__, url_prefix='/api')

# Initialize services
predictor = LoanPredictor()
preprocessor = DataPreprocessor()
df_original = preprocessor.load_and_preprocess(DATASET_PATH)
predictor.get_feature_names(df_original)


@prediction_bp.route('/predict', methods=['POST'])
def predict():
    """Make loan approval prediction"""
    try:
        data = request.json
        print(f"[DEBUG] Received data: {data}")
        
        # Handle dependents: '3+' means 3 (or more)
        dependents_val = data.get('dependents', 0)
        if dependents_val == '3+':
            dependents_val = 3
        else:
            dependents_val = int(dependents_val)
        
        # Prepare input - encode string values to numeric
        input_dict = {
            'Gender': encode_categorical('gender', data.get('gender', 'Male')),
            'Married': encode_categorical('married', data.get('married', 'No')),
            'Dependents': dependents_val,
            'Education': encode_categorical('education', data.get('education', 'Graduate')),
            'Employment_Status': encode_categorical('employment_status', data.get('employment_status', 'Salaried')),
            'Applicant_Income': float(data.get('applicant_income', 5000)),
            'Coapplicant_Income': float(data.get('coapplicant_income', 0)),
            'Loan_Amount': float(data.get('loan_amount', 100)),
            'Loan_Term': int(data.get('loan_term', 360)),
            'Credit_History': int(data.get('credit_history', 1)),
            'Property_Area': encode_categorical('property_area', data.get('property_area', 'Urban')),
            'Age': int(data.get('age', 35))
        }
        print(f"[DEBUG] Encoded input: {input_dict}")
        
        # Create DataFrame with exact column order matching model training
        input_df = pd.DataFrame([input_dict])
        print(f"[DEBUG] DataFrame created: {input_df.columns.tolist()}")
        
        # Predict
        prediction, confidence = predictor.predict(input_df)
        print(f"[DEBUG] Prediction: {prediction}, Confidence: {confidence}")
        
        return jsonify({
            'success': True,
            'data': {
                'prediction': int(prediction),
                'status': 'Approved' if prediction == 1 else 'Rejected',
                'confidence': float(confidence),
                'approval_probability': float(confidence) if prediction == 1 else float(1 - confidence),
                'rejection_probability': float(1 - confidence) if prediction == 1 else float(confidence)
            }
        })
        
    except Exception as e:
        print(f"[ERROR] Prediction failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@prediction_bp.route('/predict-batch', methods=['POST'])
def predict_batch():
    """Make predictions for multiple records"""
    try:
        data = request.json
        
        if 'records' not in data or not isinstance(data['records'], list):
            return jsonify({
                'success': False,
                'error': 'Invalid data format. Expected "records" array'
            }), 400
        
        predictions = []
        
        for record in data['records']:
            input_dict = {
                'ApplicantIncome': record.get('applicant_income', 0),
                'CoapplicantIncome': record.get('coapplicant_income', 0),
                'LoanAmount': record.get('loan_amount', 0),
                'Loan_Amount_Term': record.get('loan_term', 360),
                'Age': record.get('age', 35),
                'Employment_Years': record.get('employment_years', 0),
                'Gender': record.get('gender', 'Male'),
                'Married': record.get('married', 'Yes'),
                'Dependents': record.get('dependents', '0'),
                'Education': record.get('education', 'Graduate'),
                'Self_Employed': record.get('self_employed', 'No'),
                'Property_Area': record.get('property_area', 'Urban')
            }
            
            input_df = preprocessor.preprocess_input(input_dict)
            prediction, confidence = predictor.predict(input_df)
            
            predictions.append({
                'prediction': int(prediction),
                'status': 'Approved' if prediction == 1 else 'Rejected',
                'confidence': float(confidence)
            })
        
        return jsonify({
            'success': True,
            'data': {
                'total': len(predictions),
                'records': predictions
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
