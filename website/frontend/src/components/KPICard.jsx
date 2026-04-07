import React from 'react';
import '../styles/KPICard.css';

const KPICard = ({ label, value, subValue, color = '#1f4788' }) => {
  return (
    <div className="kpi-card">
      <div className="kpi-label">{label}</div>
      <div className="kpi-value" style={{ color }}>{value}</div>
      {subValue && <div className="kpi-subvalue">{subValue}</div>}
    </div>
  );
};

export default KPICard;
