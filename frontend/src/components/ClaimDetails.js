import React from 'react';
import './ClaimDetails.css';

export default function ClaimDetails({ analysis }) {
  return (
    <div className="claim-details">
      <h2>Detailed Claim Information</h2>

      <div className="info-grid">
        <div className="info-card">
          <h4>📋 Basic Information</h4>
          <div className="info-row">
            <span>Claimant:</span>
            <strong>{analysis.claimant_name}</strong>
          </div>
          <div className="info-row">
            <span>Claim Type:</span>
            <strong>{analysis.claim_type || 'Not specified'}</strong>
          </div>
          <div className="info-row">
            <span>Claim Date:</span>
            <strong>{analysis.claim_date}</strong>
          </div>
          <div className="info-row">
            <span>Amount:</span>
            <strong className="amount">${analysis.claim_amount.toLocaleString()}</strong>
          </div>
        </div>

        <div className="info-card">
          <h4>🏥 Provider Information</h4>
          <div className="info-row">
            <span>Provider:</span>
            <strong>{analysis.service_provider}</strong>
          </div>
          <div className="info-row">
            <span>Network Connections:</span>
            <strong>{analysis.network_connections || 0}</strong>
          </div>
          <div className="info-row">
            <span>Fraud Ring:</span>
            <strong>{analysis.fraud_ring_detected ? '⚠️ DETECTED' : '✓ NONE'}</strong>
          </div>
        </div>
      </div>

      <div className="details-grid">
        <div className="detail-card">
          <h3>🚨 Risk Indicators</h3>
          <ul>
            {analysis.fraud_ring_detected && <li>🔗 Fraud ring pattern detected</li>}
            {analysis.fraud_risk > 0.7 && <li>⚠️ High fraud probability</li>}
            {analysis.fraud_risk > 0.4 && <li>⚠️ Suspicious claim relationships</li>}
            {analysis.related_claims?.length > 0 && (
              <li>📌 {analysis.related_claims.length} related claims found</li>
            )}
            {analysis.risk_factors && analysis.risk_factors.length > 0 && (
              <li>🚩 {analysis.risk_factors.length} risk factors identified</li>
            )}
          </ul>
        </div>

        <div className="detail-card">
          <h3>📊 Feature Importance (SHAP)</h3>
          {analysis.shap_values ? (
            <div className="shap-values">
              {Object.entries(analysis.shap_values)
                .sort((a, b) => b[1] - a[1])
                .map(([key, value]) => (
                  <div key={key} className="shap-row">
                    <span>{key}</span>
                    <div className="shap-bar">
                      <div
                        className="shap-fill"
                        style={{ width: `${Math.min(value * 300, 100)}%` }}
                      />
                    </div>
                    <span className="shap-value">{(value * 100).toFixed(1)}%</span>
                  </div>
                ))}
            </div>
          ) : (
            <p>No SHAP values available</p>
          )}
        </div>
      </div>

      {analysis.related_claims && analysis.related_claims.length > 0 && (
        <div className="related-claims">
          <h3>🔗 Related Claims in Ring</h3>
          <div className="claims-list">
            {analysis.related_claims.map((claim, idx) => (
              <div key={idx} className="claim-badge">{claim}</div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
