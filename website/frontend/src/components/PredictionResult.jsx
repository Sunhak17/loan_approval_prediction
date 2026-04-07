import React from 'react';
import '../styles/PredictionResult.css';

const PredictionResult = ({ prediction, confidence }) => {
  const isApproved = prediction === 1;
  const approval_prob = isApproved ? confidence : 1 - confidence;
  const rejection_prob = 1 - approval_prob;

  return (
    <div className="prediction-result">
      <div className={`prediction-box ${isApproved ? 'approved' : 'rejected'}`}>
        {isApproved ? '✅ APPROVED' : '❌ REJECTED'}
      </div>
      
      <div className="prediction-details">
        <div className="metric">
          <div className="metric-label">Approval Probability</div>
          <div className="metric-value">{(approval_prob * 100).toFixed(1)}%</div>
        </div>
        <div className="metric">
          <div className="metric-label">Rejection Probability</div>
          <div className="metric-value">{(rejection_prob * 100).toFixed(1)}%</div>
        </div>
      </div>
      
      <div className="confidence-bar">
        <div className="confidence-fill" style={{ width: `${approval_prob * 100}%` }}></div>
      </div>
    </div>
  );
};

export default PredictionResult;
