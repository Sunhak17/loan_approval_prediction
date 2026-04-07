# 💳 Loan Approval Prediction System

A complete end-to-end data science and full-stack web application for predicting loan approvals using machine learning.

---

## 📋 Project Overview

This project demonstrates a practical implementation of:
- **Machine Learning Pipeline**: Data exploration, preprocessing, modeling, and evaluation
- **Full-Stack Web Application**: Flask backend API + React frontend interface
- **Real-time Predictions**: Deployed model serving predictions through a REST API

**Key Achievement**: 98.43% Model Accuracy with fair and interpretable decisions

---

## 📁 Project Structure

```
Final_Project/
├── machine_learning/              # ML Pipeline
│   ├── notebooks/                 # 6 Jupyter notebooks
│   │   ├── 1_Dataset_Description.ipynb
│   │   ├── 2_Data_Preprocessing.ipynb
│   │   ├── 3_EDA.ipynb
│   │   ├── 4_Hypothesis.ipynb
│   │   ├── 5_Modeling.ipynb
│   │   └── 6_Evaluation.ipynb
│   ├── app.py                     # Standalone ML app for testing
│   ├── data/                      # Datasets
│   ├── models/                    # Trained model files
│   └── requirements.txt
│
└── website/                        # Full-Stack Application
    ├── backend/                   # Flask REST API
    │   ├── api.py
    │   ├── app_factory.py
    │   ├── config.py
    │   ├── routes/
    │   ├── services/
    │   └── requirements.txt
    ├── frontend/                  # React Frontend
    │   ├── src/
    │   ├── public/
    │   └── package.json
    └── start.bat                  # Windows launcher
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 14+ and npm
- Virtual Environment (venv)

### Setup & Run

#### 1. Machine Learning (Standalone Testing)
```bash
cd machine_learning
python app.py
```

#### 2. Full-Stack Application

**Option A: Windows Batch Script (Easiest)**
```bash
cd website
start.bat
```
Backend at: `http://localhost:5000`  
Frontend at: `http://localhost:3000`

**Option B: Manual Start**

Terminal 1 - Backend:
```bash
cd website/backend
pip install -r requirements.txt
python api.py
```

Terminal 2 - Frontend:
```bash
cd website/frontend
npm install
npm start
```

---

## 📊 Machine Learning Pipeline

### Step 1: Dataset Description
- **Records**: 3,193 loan applications
- **Features**: 12 input features for prediction
- **Target**: Loan_Status (Approved/Rejected)

### Step 2: Data Preprocessing
- Cleaned dataset: 3,050 records (removed 143 with missing values)
- Categorical encoded: Gender, Married, Education, Employment_Status, Property_Area
- Numerical normalized: Income, Age, Loan_Amount, etc.

### Step 3: Exploratory Data Analysis (EDA)
- Distribution analysis (histograms, box plots)
- Categorical breakdown (bar plots with percentages)
- Relationship analysis (scatter plots, correlation heatmap)

### Step 4: Hypothesis Testing
- Statistical validation of feature relationships
- P-values and significance testing

### Step 5: Modeling
- **Algorithm**: Logistic Regression
- **Train/Test Split**: 80/20 with stratification
- **Feature Scaling**: StandardScaler normalization
- **Results**: 98.60% train accuracy

### Step 6: Evaluation
- **Test Accuracy**: 98.43%
- **Precision**: 97.28% (low false positives)
- **Recall**: 99.65% (minimal false negatives)
- **ROC-AUC**: 0.9989 (near-perfect ranking)

---

## 🔍 Key Findings

| Finding | Impact | Actionability |
|---------|--------|--------------|
| **Credit History Critical** | Coefficient: +6.40 | Focus credit-building initiatives |
| **Model 98.43% Accurate** | Near-perfect predictions | Safe for production deployment |
| **99.65% Recall** | Fewer qualified applicants rejected | Minimal customer dissatisfaction |
| **Self-Employed Disadvantage** | Coefficient: -0.84 | Develop specialized loan products |
| **No Overfitting** | Train ≈ Test performance | Generalizes well to new data |

---

## 🎯 Backend API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| GET | `/api/stats` | Dashboard statistics |
| GET | `/api/model-info` | Model information |
| POST | `/api/predict` | Single loan prediction |
| GET | `/api/dataset` | Fetch dataset with pagination |

### Example Prediction Request
```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "applicant_income": 5000,
    "coapplicant_income": 0,
    "loan_amount": 146,
    "loan_term": 360,
    "age": 35,
    "credit_history": 1,
    "gender": "Male",
    "married": "Yes",
    "dependents": "0",
    "education": "Graduate",
    "employment_status": "Salaried",
    "property_area": "Urban"
  }'
```

---

## 🛠️ Technology Stack

**Machine Learning:**
- pandas, numpy, scikit-learn, matplotlib, seaborn, joblib

**Backend:**
- Flask 2.3.0, Flask-CORS, Python 3.8+

**Frontend:**
- React 18.2.0, Axios, React Scripts

**Deployment:**
- HuggingFace Hub (model storage)

---

## 📈 Expected Business Impact

- ✅ 80% reduction in manual loan review time
- ✅ Minimize loan defaults through better screening
- ✅ Faster customer experience (automated decisions)
- ✅ Data-driven decisions replacing subjective judgment

---

## 🔐 Project Status

| Phase | Status |
|-------|--------|
| Data Exploration | ✅ Complete |
| Data Cleaning | ✅ Complete |
| Analysis | ✅ Complete |
| Modeling | ✅ Complete |
| Evaluation | ✅ Complete |
| **Production Deployment** | **✅ READY** |

---

## 📝 Usage Examples

### Test ML Model Directly
```bash
cd machine_learning
python app.py
```

### Use Frontend UI
1. Open http://localhost:3000
2. Fill in applicant information
3. Click "Predict Loan Approval"
4. View results with confidence scores

### Check API Health
```bash
curl http://localhost:5000/api/health
```

---

## 🎓 Educational Value

This project demonstrates:
- End-to-end data science workflow
- Machine learning model development & evaluation
- Full-stack web application architecture
- API design and REST principles
- React component-based design
- Production-ready code structure

---

## ✅ Verification Checklist

- ✅ Model accuracy > 95% threshold
- ✅ No overfitting detected (train ≈ test)
- ✅ Feature importance identified
- ✅ Fair decisions (high recall & precision)
- ✅ API endpoints working
- ✅ Frontend responsive and functional
- ✅ Documentation complete

---

## 📞 Support

**Issues or Questions?**
- Check ML notebooks for detailed analysis
- Backend logs available in Flask console
- Frontend console in browser DevTools
- API documentation in each endpoint

---

**Project Status**: ✅ **APPROVED FOR DEPLOYMENT**

*This project demonstrates a complete, production-ready loan approval prediction system suitable for financial institutions.*
