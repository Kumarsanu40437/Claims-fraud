import React, { useState } from 'react';
import axios from 'axios';
import './TextAnalyzer.css';

const TextAnalyzer = ({ onClaimAdded }) => {
  const [text, setText] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const analyzeText = async (e) => {
    e.preventDefault();
    if (!text.trim()) {
      setError('Please enter a claim description.');
      return;
    }

    setLoading(true);
    setError('');
    setResult(null);

    try {
      const response = await axios.post(`${process.env.REACT_APP_API_URL || 'http://localhost:8000'}/api/analyze-text`, {
        text: text
      });
      setResult(response.data);
      if (onClaimAdded) {
        onClaimAdded();
      }
    } catch (err) {
      setError(err.response?.data?.detail || err.message || 'An error occurred during analysis.');
    } finally {
      setLoading(false);
    }
  };

  const getRiskColor = (category) => {
    switch (category?.toLowerCase()) {
      case 'low': return '#4caf50';
      case 'medium': return '#ff9800';
      case 'high': return '#f44336';
      default: return '#9e9e9e';
    }
  };

  return (
    <div className="text-analyzer-container">
      <h2>Smart Claim Detective</h2>
      <p>Paste an unstructured claim description, doctor's note, or accident report to instantly extract entities and detect fraud risk.</p>
      
      <form onSubmit={analyzeText} className="analyzer-form">
        <textarea
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="e.g., John Doe claims his Honda Civic was rear-ended by a truck at 5th Ave on Tuesday. The doctor is Dr. Nick Riviera."
          rows={6}
          className="analyzer-textarea"
        />
        <button type="submit" disabled={loading} className="analyzer-button">
          {loading ? 'Analyzing...' : 'Analyze Text'}
        </button>
      </form>

      {error && <div className="error-message">{error}</div>}

      {result && (
        <div className="analyzer-result">
          <div className="risk-banner" style={{ backgroundColor: getRiskColor(result.risk_category) }}>
            <h3>Risk Assessment: {result.risk_category}</h3>
            <p>Score: {result.fraud_risk_score}/100</p>
          </div>
          {result.claim_id && (
            <div className="claim-saved-badge" style={{ padding: '8px 16px', backgroundColor: 'var(--secondary)', borderBottom: '1px solid var(--border)', fontSize: '0.8125rem', color: 'var(--muted-foreground)' }}>
              Successfully saved to database as Claim ID: <strong style={{ color: 'var(--foreground)' }}>{result.claim_id}</strong>
            </div>
          )}
          
          <div className="result-details">
            <div className="explanation-section">
              <h4>Detective's Verdict</h4>
              <p>{result.explanation}</p>
            </div>

            <div className="entities-section">
              <h4>Extracted Entities</h4>
              <ul>
                <li><strong>Claimant:</strong> {result.extracted_entities?.claimant || 'Not found'}</li>
                <li><strong>Doctor:</strong> {result.extracted_entities?.doctor || 'Not found'}</li>
                <li><strong>Location:</strong> {result.extracted_entities?.location || 'Not found'}</li>
                <li><strong>Amount:</strong> {result.extracted_entities?.amount || 'Not found'}</li>
                <li>
                  <strong>Vehicles:</strong>{' '}
                  {result.extracted_entities?.vehicles?.length > 0 
                    ? result.extracted_entities.vehicles.join(', ') 
                    : 'Not found'}
                </li>
              </ul>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default TextAnalyzer;
