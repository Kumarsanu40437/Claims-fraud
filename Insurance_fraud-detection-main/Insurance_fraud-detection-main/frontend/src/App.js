import React, { useState, useEffect } from 'react';
import './App.css';
import ClaimDetails from './components/ClaimDetails';
import FraudAnalysis from './components/FraudAnalysis';
import FraudRingVisualizer from './components/FraudRingVisualizer';

function App() {
  const [claimId, setClaimId] = useState('');
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleAnalyze = async (e) => {
    e.preventDefault();
    if (!claimId.trim()) {
      setError('Please enter a claim ID');
      return;
    }

    setLoading(true);
    setError('');
    try {
      const response = await fetch(`/api/fraud-detection/claim/${claimId}`);
      if (!response.ok) {
        throw new Error('Failed to analyze claim');
      }
      const data = await response.json();
      setAnalysis(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="header">
        <h1>Insurance Fraud Detection System</h1>
        <p>Graph-based Fraud Ring Detection & Investigation</p>
      </header>

      <main className="container">
        <section className="search-section">
          <form onSubmit={handleAnalyze}>
            <input
              type="text"
              placeholder="Enter Claim ID (e.g., CLM_12345)"
              value={claimId}
              onChange={(e) => setClaimId(e.target.value)}
              className="search-input"
            />
            <button type="submit" disabled={loading} className="search-button">
              {loading ? 'Analyzing...' : 'Analyze Claim'}
            </button>
          </form>
          {error && <div className="error-message">{error}</div>}
        </section>

        {analysis && (
          <div className="results">
            <div className="grid">
              <FraudAnalysis analysis={analysis} />
              <FraudRingVisualizer analysis={analysis} />
            </div>
            <ClaimDetails analysis={analysis} />
          </div>
        )}

        {!analysis && !loading && (
          <div className="empty-state">
            <h2>Welcome to Fraud Detection</h2>
            <p>Enter a claim ID above to analyze fraud risk and detect organized fraud rings.</p>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;
