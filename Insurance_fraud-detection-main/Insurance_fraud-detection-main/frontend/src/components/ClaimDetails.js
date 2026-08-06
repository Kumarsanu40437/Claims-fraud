import React from 'react';
import './ClaimDetails.css';

export default function ClaimDetails({ analysis }) {
  return (
    <div className="claim-details">
      <h2>Detailed Analysis</h2>

      <div className="details-grid">
        <div className="detail-card">
          <h3>Risk Indicators</h3>
          <ul>
            {analysis.fraud_ring_detected && <li>✓ Fraud ring pattern detected</li>}
            {analysis.fraud_risk > 0.7 && <li>✓ High fraud probability</li>}
            {analysis.fraud_risk > 0.4 && <li>✓ Suspicious claim relationships</li>}
            {analysis.related_claims?.length > 0 && (
              <li>✓ {analysis.related_claims.length} related claims found</li>
            )}
          </ul>
        </div>

        <div className="detail-card">
          <h3>Recommendation</h3>
          <div className={`recommendation ${analysis.recommendation.toLowerCase()}`}>
            {analysis.recommendation}
          </div>
          <p className="recommendation-text">
            {analysis.explanation}
          </p>
        </div>
      </div>

      {analysis.related_claims && analysis.related_claims.length > 0 && (
        <div className="related-claims">
          <h3>Related Claims</h3>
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
