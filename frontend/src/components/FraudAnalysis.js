import React from 'react';
import './FraudAnalysis.css';

export default function FraudAnalysis({ analysis }) {
  const fraudRisk = (analysis.fraud_risk * 100).toFixed(1);
  const riskLevel = analysis.fraud_risk_level || (analysis.fraud_risk > 0.7 ? 'high' : analysis.fraud_risk > 0.4 ? 'medium' : 'low');
  const riskColor = riskLevel === 'high' ? '#e74c3c' : riskLevel === 'medium' ? '#f39c12' : '#2ecc71';
  const riskStatus = analysis.is_fraud ? 'FLAGGED' : 'CLEAR';

  return (
    <div className="fraud-analysis">
      <h2>Fraud Risk Assessment</h2>

      <div className="risk-meter">
        <div className="risk-circle" style={{ borderColor: riskColor }}>
          <div className="risk-value">{fraudRisk}%</div>
          <div className="risk-label">{riskLevel.toUpperCase()} Risk</div>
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
            {riskStatus}
          </span>
        </div>
        <div className="detail-item">
          <span className="label">Investigation:</span>
          <span className="value">
            {analysis.investigation_status || (analysis.fraud_ring_detected ? '⚠️ Under Review' : '✓ Approved')}
          </span>
        </div>
        <div className="detail-item">
          <span className="label">Related Claims:</span>
          <span className="value">{analysis.related_claims?.length || 0} found</span>
        </div>
        <div className="detail-item">
          <span className="label">Confidence:</span>
          <span className="value">{((analysis.confidence_score || 0.95) * 100).toFixed(0)}%</span>
        </div>
      </div>

      <div className="explanation">
        <h3>Risk Factors</h3>
        <ul className="risk-factors">
          {analysis.risk_factors && analysis.risk_factors.length > 0 ? (
            analysis.risk_factors.map((factor, idx) => (
              <li key={idx}>📌 {factor}</li>
            ))
          ) : (
            <li>No significant risk factors detected</li>
          )}
        </ul>
      </div>

      {analysis.leakage_estimate && (
        <div className="leakage-estimate">
          <p><strong>Estimated Leakage:</strong> ${analysis.leakage_estimate.toLocaleString()}</p>
        </div>
      )}
    </div>
  );
}
