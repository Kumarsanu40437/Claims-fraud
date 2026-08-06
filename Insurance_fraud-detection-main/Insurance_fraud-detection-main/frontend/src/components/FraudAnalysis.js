import React from 'react';
import './FraudAnalysis.css';

export default function FraudAnalysis({ analysis }) {
  const fraudRisk = (analysis.fraud_risk * 100).toFixed(1);
  const riskLevel = analysis.fraud_risk > 0.7 ? 'High' : analysis.fraud_risk > 0.4 ? 'Medium' : 'Low';
  const riskColor = analysis.fraud_risk > 0.7 ? '#dc3545' : analysis.fraud_risk > 0.4 ? '#ffc107' : '#28a745';

  return (
    <div className="fraud-analysis">
      <h2>Fraud Risk Assessment</h2>

      <div className="risk-meter">
        <div className="risk-circle" style={{ borderColor: riskColor }}>
          <div className="risk-value">{fraudRisk}%</div>
          <div className="risk-label">{riskLevel} Risk</div>
        </div>
      </div>

      <div className="details">
        <div className="detail-item">
          <span className="label">Claim ID:</span>
          <span className="value">{analysis.claim_id}</span>
        </div>
        <div className="detail-item">
          <span className="label">Status:</span>
          <span className="value" style={{ color: riskColor, fontWeight: 'bold' }}>
            {analysis.recommendation}
          </span>
        </div>
        <div className="detail-item">
          <span className="label">Fraud Ring Detected:</span>
          <span className="value">
            {analysis.fraud_ring_detected ? '⚠️ Yes' : '✓ No'}
          </span>
        </div>
        <div className="detail-item">
          <span className="label">Related Claims:</span>
          <span className="value">{analysis.related_claims?.length || 0} found</span>
        </div>
      </div>

      <div className="explanation">
        <h3>Key Finding</h3>
        <p>{analysis.explanation}</p>
      </div>
    </div>
  );
}
