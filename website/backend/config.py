# Configuration settings for the application
import os

# Project paths - shared at project root level
WEBSITE_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FINAL_PROJECT_ROOT = os.path.dirname(WEBSITE_ROOT)
BACKEND_DIR = os.path.join(WEBSITE_ROOT, 'backend')

# Use shared data/models at project root (preferred)
DATA_DIR = os.path.join(FINAL_PROJECT_ROOT, 'data')
MODELS_DIR = os.path.join(FINAL_PROJECT_ROOT, 'models')

# Fallback to local website copies if shared not available
if not os.path.exists(DATA_DIR):
    DATA_DIR = os.path.join(WEBSITE_ROOT, 'data')
if not os.path.exists(DATA_DIR):
    DATA_DIR = os.path.join(BACKEND_DIR, 'data')
    
if not os.path.exists(MODELS_DIR):
    MODELS_DIR = os.path.join(WEBSITE_ROOT, 'models')
if not os.path.exists(MODELS_DIR):
    MODELS_DIR = os.path.join(BACKEND_DIR, 'models')

# HuggingFace model configuration
HF_REPO_ID = "tozenz/loan-approval-model"
HF_MODEL_FILE = "loan_model.pkl"
HF_SCALER_FILE = "scaler.pkl"
USE_HUGGINGFACE = True  # Set to False for local testing, True for production

# Model files paths
MODEL_PATH = os.path.join(MODELS_DIR, 'loan_model.pkl')
SCALER_PATH = os.path.join(MODELS_DIR, 'scaler.pkl')

# Dataset - use cleaned data from shared project root
DATASET_PATH = os.path.join(DATA_DIR, 'loan_dataset_cleaned.csv')
# Fallback to original if cleaned not found
if not os.path.exists(DATASET_PATH):
    DATASET_PATH = os.path.join(DATA_DIR, 'loan_dataset.csv')

# Model configuration
MODEL_TYPE = "Logistic Regression"
TRAIN_TEST_SPLIT = 0.2
RANDOM_STATE = 42
MAX_ITER = 1000

# Feature configuration
TARGET_COLUMN = 'Loan_Status'
EXCLUDE_COLUMNS = ['Loan_ID', 'Loan_Status', 'Loan_Status_Encoded']

# Streamlit configuration
STREAMLIT_THEME = "light"
PAGE_ICON = "💳"
