import React from 'react';
import '../styles/InputSection.css';

const InputSection = ({ title, children }) => {
  return (
    <div className="input-section">
      <div className="section-title">{title}</div>
      {children}
    </div>
  );
};

export default InputSection;
