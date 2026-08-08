import React from 'react';
import './FraudRingVisualizer.css';

export default function FraudRingVisualizer({ analysis }) {
  const relatedClaims = analysis.related_claims || [];

  return (
    <div className="fraud-ring-visualizer">
      <h2>Fraud Ring Network</h2>

      {relatedClaims.length > 0 ? (
        <div className="network-viz">
          <div className="network-center">
            <div className="node center-node">{analysis.claim_id}</div>
          </div>

          <div className="network-edges">
            {relatedClaims.map((claim, idx) => (
              <div
                key={idx}
                className="edge"
                style={{
                  transform: `rotate(${(360 / relatedClaims.length) * idx}deg)`,
                }}
              />
            ))}
          </div>

          <div className="network-nodes">
            {relatedClaims.map((claim, idx) => (
              <div
                key={idx}
                className="node related-node"
                style={{
                  transform: `rotate(${(360 / relatedClaims.length) * idx}deg) translateY(-120px) rotate(-${(360 / relatedClaims.length) * idx}deg)`,
                }}
              >
                {claim}
              </div>
            ))}
          </div>
        </div>
      ) : (
        <div className="no-ring">
          <p>No fraud ring detected</p>
          <p className="small">This claim appears isolated</p>
        </div>
      )}

      <div className="ring-stats">
        <div className="stat">
          <span className="stat-label">Ring Size</span>
          <span className="stat-value">{relatedClaims.length + 1}</span>
        </div>
        <div className="stat">
          <span className="stat-label">Connections</span>
          <span className="stat-value">{relatedClaims.length}</span>
        </div>
      </div>
    </div>
  );
}
