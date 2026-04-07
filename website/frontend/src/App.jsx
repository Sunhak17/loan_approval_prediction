import React, { useState, useEffect } from 'react';
import { apiService } from './services/api';
import KPICard from './components/KPICard';
import InputSection from './components/InputSection';
import PredictionResult from './components/PredictionResult';
import DatasetViewer from './components/DatasetViewer';
import './styles/App.css';

function App() {
  // State for page navigation
  const [currentPage, setCurrentPage] = useState('predict');
  
  // State for stats
  const [stats, setStats] = useState(null);
  const [modelInfo, setModelInfo] = useState(null);
  
  // State for form inputs
  const [formData, setFormData] = useState({
    applicant_income: 5000,
    coapplicant_income: 0,
    loan_amount: 146,
    loan_term: 360,
    age: 35,
    credit_history: 1,
    gender: 'Male',
    married: 'Yes',
    dependents: '0',
    education: 'Graduate',
    employment_status: 'Salaried',
    property_area: 'Urban'
  });
  
  // State for prediction
  const [prediction, setPrediction] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Load data on component mount
  useEffect(() => {
    loadInitialData();
  }, []);

  const loadInitialData = async () => {
    try {
      const [statsRes, modelRes] = await Promise.all([
        apiService.getStats(),
        apiService.getModelInfo()
      ]);
      
      setStats(statsRes.data.data);
      setModelInfo(modelRes.data.data);
    } catch (err) {
      setError('Failed to load data: ' + err.message);
    }
  };

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    // Keep numeric fields as entered (don't round or convert)
    let processedValue = value;
    if (['applicant_income', 'coapplicant_income', 'loan_amount', 'loan_term', 'age', 'credit_history'].includes(name)) {
      // Allow empty string or convert to number (preserve exact value)
      processedValue = value === '' ? '' : (isNaN(value) ? 0 : Number(value));
    }
    setFormData(prev => ({
      ...prev,
      [name]: processedValue
    }));
  };

  const handlePredict = async () => {
    setLoading(true);
    setError(null);
    
    try {
      const response = await apiService.predict(formData);
      setPrediction(response.data.data);
    } catch (err) {
      setError('Prediction failed: ' + err.message);
      setPrediction(null);
    } finally {
      setLoading(false);
    }
  };

  const formatCurrency = (value) => {
    if (value >= 1000000) return `$${(value / 1000000).toFixed(1)}M`;
    if (value >= 1000) return `$${(value / 1000).toFixed(1)}K`;
    return `$${value.toFixed(2)}`;
  };

  return (
    <div className="app">
      {/* Header */}
      <header className="header-container">
        <h1 className="header-title">💳 Loan Approval App</h1>
        
        {/* Navigation Tabs */}
        <nav className="nav-tabs">
          <button 
            className={`nav-tab ${currentPage === 'predict' ? 'active' : ''}`}
            onClick={() => setCurrentPage('predict')}
          >
            🔮 Predictor
          </button>
          <button 
            className={`nav-tab ${currentPage === 'dataset' ? 'active' : ''}`}
            onClick={() => setCurrentPage('dataset')}
          >
            📊 Dataset
          </button>
        </nav>
      </header>

      {/* Conditional Page Rendering */}
      {currentPage === 'predict' ? (
        <>
          {/* Dashboard KPIs */}
          {stats && (
            <section className="kpi-section">
              <div className="kpi-grid">
                <KPICard 
                  label="Total Applications" 
                  value={stats.total_applications}
                />
                <KPICard 
              label="Approved" 
              value={stats.approved}
              subValue={`✓ ${stats.approval_rate.toFixed(1)}%`}
              color="#28a745"
            />
            <KPICard 
              label="Rejected" 
              value={stats.rejected}
              subValue={`✗ ${(100 - stats.approval_rate).toFixed(1)}%`}
              color="#dc3545"
            />
            <KPICard 
              label="Avg Loan Amount" 
              value={formatCurrency(stats.avg_loan_amount)}
            />
            <KPICard 
              label="Total Loans" 
              value={formatCurrency(stats.total_loan_amount)}
            />
          </div>
        </section>
      )}

      <hr className="divider" />

      {/* Main Content */}
      <div className="main-content">
        <div className="form-section">
          <h2>📋 Applicant Information</h2>

          {/* Personal Information */}
          <InputSection title="👤 Personal Information">
            <div className="input-row">
              <div className="input-group">
                <label htmlFor="age">Age (years)</label>
                <input
                  type="number"
                  id="age"
                  name="age"
                  value={formData.age}
                  onChange={handleInputChange}
                />
              </div>
              <div className="input-group">
                <label htmlFor="gender">Gender</label>
                <select id="gender" name="gender" value={formData.gender} onChange={handleInputChange}>
                  <option value="Male">Male</option>
                  <option value="Female">Female</option>
                </select>
              </div>
            </div>
            <div className="input-row">
              <div className="input-group">
                <label htmlFor="married">Married</label>
                <select id="married" name="married" value={formData.married} onChange={handleInputChange}>
                  <option value="Yes">Yes</option>
                  <option value="No">No</option>
                </select>
              </div>
              <div className="input-group">
                <label htmlFor="dependents">Number of Dependents</label>
                <select id="dependents" name="dependents" value={formData.dependents} onChange={handleInputChange}>
                  <option value="0">0</option>
                  <option value="1">1</option>
                  <option value="2">2</option>
                  <option value="3+">3+</option>
                </select>
              </div>
            </div>
          </InputSection>

          {/* Financial Information */}
          <InputSection title="💰 Financial Information">
            <div className="input-row">
              <div className="input-group">
                <label htmlFor="applicant_income">Applicant Income ($)</label>
                <input
                  type="number"
                  id="applicant_income"
                  name="applicant_income"
                  value={formData.applicant_income}
                  onChange={handleInputChange}
                />
              </div>
              <div className="input-group">
                <label htmlFor="coapplicant_income">Co-applicant Income ($)</label>
                <input
                  type="number"
                  id="coapplicant_income"
                  name="coapplicant_income"
                  value={formData.coapplicant_income}
                  onChange={handleInputChange}
                />
              </div>
            </div>
            <div className="input-row">
              <div className="input-group">
                <label htmlFor="loan_amount">Loan Amount ($1000s)</label>
                <input
                  type="number"
                  id="loan_amount"
                  name="loan_amount"
                  value={formData.loan_amount}
                  onChange={handleInputChange}
                />
              </div>
              <div className="input-group">
                <label htmlFor="loan_term">Loan Term (months)</label>
                <input
                  type="number"
                  id="loan_term"
                  name="loan_term"
                  value={formData.loan_term}
                  onChange={handleInputChange}
                />
              </div>
            </div>
          </InputSection>

          {/* Employment & Education */}
          <InputSection title="✏️ Employment & Education">
            <div className="input-row">
              <div className="input-group">
                <label htmlFor="employment_status">Employment Status</label>
                <select id="employment_status" name="employment_status" value={formData.employment_status} onChange={handleInputChange}>
                  <option value="Salaried">Salaried</option>
                  <option value="Self-Employed">Self-Employed</option>
                  <option value="Unemployed">Unemployed</option>
                </select>
              </div>
              <div className="input-group">
                <label htmlFor="education">Education</label>
                <select id="education" name="education" value={formData.education} onChange={handleInputChange}>
                  <option value="Graduate">Graduate</option>
                  <option value="Not Graduate">Not Graduate</option>
                </select>
              </div>
            </div>
            <div className="input-row">
              <div className="input-group">
                <label htmlFor="credit_history">Credit History</label>
                <select id="credit_history" name="credit_history" value={formData.credit_history} onChange={handleInputChange}>
                  <option value="1">Yes (Good)</option>
                  <option value="0">No (Poor/None)</option>
                </select>
              </div>
              <div className="input-group">
                <label htmlFor="property_area">Property Area</label>
                <select id="property_area" name="property_area" value={formData.property_area} onChange={handleInputChange}>
                  <option value="Urban">Urban</option>
                  <option value="Semiurban">Semiurban</option>
                  <option value="Rural">Rural</option>
                </select>
              </div>
            </div>
          </InputSection>

          {/* Predict Button */}
          <button 
            className="predict-btn" 
            onClick={handlePredict}
            disabled={loading}
          >
            {loading ? 'Predicting...' : '🎯 Predict Loan Approval'}
          </button>

          {/* Error Message */}
          {error && <div className="error-message">{error}</div>}
        </div>

        {/* Prediction Result Panel */}
        <div className="result-section">
          <h2>📊 Prediction Result</h2>
          <div className="result-box">
            {prediction ? (
              <PredictionResult 
                prediction={prediction.prediction}
                confidence={prediction.confidence}
              />
            ) : (
              <div className="no-prediction">
                <p>👉 Fill the form and click Predict to see results</p>
              </div>
            )}
          </div>

          {/* Application Summary */}
          <div className="summary-section">
            <h3>📝 Application Summary</h3>
            <div className="summary-grid">
              <div className="summary-card">
                <div className="summary-icon">💰</div>
                <div className="summary-content">
                  <span className="summary-label">Applicant Income</span>
                  <span className="summary-value">${formData.applicant_income.toLocaleString()}</span>
                </div>
              </div>
              
              <div className="summary-card">
                <div className="summary-icon">🏦</div>
                <div className="summary-content">
                  <span className="summary-label">Loan Amount</span>
                  <span className="summary-value">${formData.loan_amount.toLocaleString()}</span>
                </div>
              </div>

              <div className="summary-card">
                <div className="summary-icon">📅</div>
                <div className="summary-content">
                  <span className="summary-label">Loan Term</span>
                  <span className="summary-value">{formData.loan_term} months</span>
                </div>
              </div>

              <div className="summary-card">
                <div className="summary-icon">👤</div>
                <div className="summary-content">
                  <span className="summary-label">Age & Gender</span>
                  <span className="summary-value">{formData.age} years, {formData.gender}</span>
                </div>
              </div>

              <div className="summary-card">
                <div className="summary-icon">🎓</div>
                <div className="summary-content">
                  <span className="summary-label">Education & Status</span>
                  <span className="summary-value">{formData.education} • {formData.employment_status}</span>
                </div>
              </div>

              <div className="summary-card">
                <div className="summary-icon">✓</div>
                <div className="summary-content">
                  <span className="summary-label">Credit History</span>
                  <span className="summary-value">{formData.credit_history == 1 ? 'Good' : 'Poor'}</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

        </>
      ) : (
        <DatasetViewer />
      )}

      {/* Footer */}
      <footer className="footer">
        <div className="footer-grid">
          <div className="footer-section">
            <h4>ℹ️ Model Info</h4>
            {modelInfo && (
              <>
                <p><strong>Type:</strong> {modelInfo.type}</p>
                <p><strong>Features:</strong> {modelInfo.features}</p>
                <p><strong>Status:</strong> {modelInfo.status}</p>
              </>
            )}
          </div>
          <div className="footer-section">
            <h4>📊 Dataset Stats</h4>
            {stats && (
              <>
                <p><strong>Total Records:</strong> {stats.total_applications}</p>
                <p><strong>Approval Rate:</strong> {stats.approval_rate.toFixed(1)}%</p>
                <p><strong>Avg Age:</strong> {stats.avg_age.toFixed(1)} years</p>
              </>
            )}
          </div>
          <div className="footer-section">
            <h4>🚀 Features</h4>
            <p>✓ Real-time predictions</p>
            <p>✓ Instant results</p>
            <p>✓ Model integrated</p>
          </div>
        </div>
      </footer>
    </div>
  );
}

export default App;
