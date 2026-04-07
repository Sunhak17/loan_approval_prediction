"""
Loan Approval Prediction App
Test script to demonstrate the trained model in production use
"""

import pandas as pd
import numpy as np
import joblib
import os
from pathlib import Path

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent

print("=" * 70)
print("LOAN APPROVAL PREDICTION APPLICATION")
print("=" * 70)

# Load trained model and scaler
try:
    model_path = PROJECT_ROOT / "models" / "loan_model.pkl"
    scaler_path = PROJECT_ROOT / "models" / "scaler.pkl"
    
    print(f"\n📂 Loading model from: {model_path}")
    model = joblib.load(model_path)
    
    print(f"📂 Loading scaler from: {scaler_path}")
    scaler = joblib.load(scaler_path)
    
    print("✅ Model and scaler loaded successfully!")
except FileNotFoundError as e:
    print(f"❌ Error: {e}")
    print("Make sure to run Notebook 5 (Modeling) first to generate model files")
    exit()

# Load cleaned data for reference
try:
    data_path = PROJECT_ROOT / "data" / "loan_dataset_cleaned.csv"
    df = pd.read_csv(data_path)
    print(f"✅ Cleaned dataset loaded: {df.shape[0]} records")
except FileNotFoundError:
    print("⚠️  Warning: Cleaned dataset not found")
    df = None

print("\n" + "=" * 70)
print("TEST 1: PREDICT ON RANDOM TEST SAMPLES")
print("=" * 70)

if df is not None:
    # Select random samples for prediction
    test_samples = df.drop(['Loan_ID', 'Loan_Status'], axis=1).sample(3, random_state=42)
    actual_labels = df.loc[test_samples.index, 'Loan_Status'].values
    
    print(f"\nTesting on 3 random samples:")
    
    # Scale the test samples
    test_scaled = scaler.transform(test_samples)
    
    # Make predictions
    predictions = model.predict(test_scaled)
    probabilities = model.predict_proba(test_scaled)
    
    for idx, (i, row) in enumerate(test_samples.iterrows()):
        pred = predictions[idx]
        prob = probabilities[idx]
        actual = actual_labels[idx]
        
        print(f"\n--- Sample {idx + 1} ---")
        print(f"  Gender: {int(row['Gender'])} | Married: {int(row['Married'])} | Education: {int(row['Education'])}")
        print(f"  Income: ₹{int(row['Applicant_Income'])} | Credit History: {int(row['Credit_History'])}")
        print(f"  Prediction: {'APPROVED ✅' if pred == 1 else 'REJECTED ❌'}")
        print(f"  Confidence: {max(prob)*100:.2f}%")
        print(f"  Probability (Rejected): {prob[0]*100:.2f}% | Probability (Approved): {prob[1]*100:.2f}%")
        print(f"  Actual: {'APPROVED ✅' if actual == 1 else 'REJECTED ❌'}")
        print(f"  Correct: {'✓' if pred == actual else '✗'}")

print("\n" + "=" * 70)
print("TEST 2: PREDICT ON CUSTOM INPUT")
print("=" * 70)

# Create a custom test case
custom_applicant = pd.DataFrame({
    'Gender': [1],                      # 1 = Male
    'Married': [1],                     # 1 = Married
    'Dependents': [1],                  # 1 dependent
    'Education': [1],                   # 1 = Graduate
    'Employment_Status': [1],           # 1 = Salaried
    'Applicant_Income': [5000],         # ₹5000 monthly
    'Coapplicant_Income': [3000],       # ₹3000 spouse income
    'Loan_Amount': [150],               # ₹150,000 loan
    'Loan_Term': [360],                 # 30 years
    'Credit_History': [1],              # 1 = Good credit
    'Property_Area': [2],               # 2 = Urban
    'Age': [35]                         # 35 years old
})

print("\n📋 Custom Applicant Profile:")
print(f"  Age: 35 years")
print(f"  Income: ₹5,000/month (+ ₹3,000 spouse)")
print(f"  Loan Amount: ₹150,000")
print(f"  Credit History: Good ✓")
print(f"  Education: Graduate")
print(f"  Status: Married with 1 dependent")

# Scale and predict
custom_scaled = scaler.transform(custom_applicant)
custom_pred = model.predict(custom_scaled)
custom_prob = model.predict_proba(custom_scaled)

print(f"\n🎯 Prediction Results:")
print(f"  Decision: {'✅ APPROVED' if custom_pred[0] == 1 else '❌ REJECTED'}")
print(f"  Confidence: {max(custom_prob[0])*100:.2f}%")
print(f"  Rejection Probability: {custom_prob[0][0]*100:.2f}%")
print(f"  Approval Probability: {custom_prob[0][1]*100:.2f}%")

print("\n" + "=" * 70)
print("✅ APPLICATION TEST COMPLETE")
print("=" * 70)

print("\n📌 Model Information:")
print(f"  - Model Type: Logistic Regression")
print(f"  - Features Used: 12")
print(f"  - Training Accuracy: 98.60%")
print(f"  - Test Accuracy: 98.43%")
print(f"  - ROC-AUC Score: 0.9989")

print("\n📊 Feature Importance (Top 5):")
feature_names = custom_applicant.columns
feature_importance = pd.DataFrame({
    'Feature': feature_names,
    'Coefficient': model.coef_[0]
}).sort_values('Coefficient', ascending=False)

for idx, (_, row) in enumerate(feature_importance.head(5).iterrows(), 1):
    print(f"  {idx}. {row['Feature']}: {row['Coefficient']:.4f}")

print("\n" + "=" * 70)
