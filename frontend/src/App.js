import React, { useState, useEffect } from 'react';
import './App.css';
import Dashboard from './components/Dashboard';
import ClaimDetails from './components/ClaimDetails';
import FraudAnalysis from './components/FraudAnalysis';
import FraudRingVisualizer from './components/FraudRingVisualizer';
import AIChatbot from './components/AIChatbot';
import Fraud3DVisualization from './components/Fraud3DVisualization';
import DummyData from './utils/dummyData';

function App() {
  const [currentPage, setCurrentPage] = useState('dashboard');
  const [claimId, setClaimId] = useState('');
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [allClaims, setAllClaims] = useState([]);
  const [darkMode, setDarkMode] = useState(false);

  useEffect(() => {
    const dummyClaims = DummyData.generateDummyClaims(100);
    setAllClaims(dummyClaims);
  }, []);

  const handleAnalyze = async (e) => {
    e.preventDefault();
    if (!claimId.trim()) {
      setError('Please enter a claim ID');
      return;
    }

    setLoading(true);
    setError('');
    try {
      const claim = allClaims.find(c => c.claim_id.toLowerCase() === claimId.toLowerCase());

      if (!claim) {
        throw new Error('Claim not found');
      }

      setAnalysis(claim);
      setCurrentPage('analysis');
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleSelectClaim = (claim) => {
    setAnalysis(claim);
    setClaimId(claim.claim_id);
    setCurrentPage('analysis');
  };

  return (
    <div className={`app ${darkMode ? 'dark-mode' : ''}`}>
      <header className="header">
        <div className="header-content">
          <h1>🔍 Insurance Fraud Detection System</h1>
          <p>AI-Powered Fraud Ring Detection & Investigation</p>
        </div>
        <button className="theme-toggle" onClick={() => setDarkMode(!darkMode)}>
          {darkMode ? '☀️' : '🌙'}
        </button>
      </header>

      <nav className="navbar">
        <button
          className={`nav-button ${currentPage === 'dashboard' ? 'active' : ''}`}
          onClick={() => setCurrentPage('dashboard')}
        >
          📊 Dashboard
        </button>
        <button
          className={`nav-button ${currentPage === 'analysis' ? 'active' : ''}`}
          onClick={() => setCurrentPage('analysis')}
          disabled={!analysis}
        >
          🔎 Analysis
        </button>
        <button
          className={`nav-button ${currentPage === 'search' ? 'active' : ''}`}
          onClick={() => setCurrentPage('search')}
        >
          🔍 Search
        </button>
        <button
          className={`nav-button ${currentPage === '3d' ? 'active' : ''}`}
          onClick={() => setCurrentPage('3d')}
        >
          🎯 3D Viz
        </button>
        <button
          className={`nav-button ${currentPage === 'info' ? 'active' : ''}`}
          onClick={() => setCurrentPage('info')}
        >
          ℹ️ Info
        </button>
      </nav>

      <main className="container">
        {currentPage === 'dashboard' && (
          <Dashboard
            claims={allClaims}
            onSelectClaim={handleSelectClaim}
          />
        )}

        {currentPage === 'search' && (
          <section className="search-section">
            <h2>🔍 Search Claims</h2>
            <form onSubmit={handleAnalyze}>
              <input
                type="text"
                placeholder="Enter Claim ID (e.g., CLM_00001)"
                value={claimId}
                onChange={(e) => setClaimId(e.target.value)}
                className="search-input"
              />
              <button type="submit" disabled={loading} className="search-button">
                {loading ? 'Analyzing...' : 'Analyze Claim'}
              </button>
            </form>
            {error && <div className="error-message">❌ {error}</div>}

            <div className="recent-claims">
              <h3>📌 Quick Access</h3>
              <div className="claims-list">
                {allClaims.slice(0, 10).map(claim => (
                  <div
                    key={claim.claim_id}
                    className="claim-card"
                    onClick={() => handleSelectClaim(claim)}
                  >
                    <strong>{claim.claim_id}</strong>
                    <span>${claim.claim_amount.toLocaleString()}</span>
                    <span className={`risk-badge risk-${claim.fraud_risk_level}`}>
                      {claim.fraud_risk_level.toUpperCase()}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          </section>
        )}

        {currentPage === 'analysis' && analysis && (
          <div className="results">
            <h2>📋 Claim Analysis: {analysis.claim_id}</h2>
            <div className="analysis-grid">
              <FraudAnalysis analysis={analysis} />
              <FraudRingVisualizer analysis={analysis} />
            </div>
            <ClaimDetails analysis={analysis} />
          </div>
        )}

        {currentPage === 'analysis' && !analysis && (
          <div className="empty-state">
            <h2>No Claim Selected</h2>
            <p>Go to Dashboard or Search to select a claim for analysis.</p>
          </div>
        )}

        {currentPage === '3d' && (
          <div className="visualization-page">
            <Fraud3DVisualization />
            <div className="viz-info">
              <h3>📊 Understanding the 3D Visualization</h3>
              <div className="info-grid">
                <div className="info-card">
                  <h4>🟢 Green Points (Low Risk)</h4>
                  <p>Claims with fraud risk below 40%. Generally approved with minimal review.</p>
                </div>
                <div className="info-card">
                  <h4>🟡 Yellow Points (Medium Risk)</h4>
                  <p>Claims with risk between 40-70%. Require standard fraud checks.</p>
                </div>
                <div className="info-card">
                  <h4>🔴 Red Points (High Risk)</h4>
                  <p>Claims with risk above 70%. Require detailed investigation.</p>
                </div>
              </div>
            </div>
          </div>
        )}

        {currentPage === 'info' && (
          <div className="info-section">
            <h2>ℹ️ System Information & FAQ</h2>
            <div className="info-grid">
              <div className="info-card">
                <h3>❓ What is Fraud Detection?</h3>
                <p>Fraud detection uses AI and machine learning to identify suspicious insurance claims that may be fraudulent.</p>
              </div>
              <div className="info-card">
                <h3>🔗 What is a Fraud Ring?</h3>
                <p>A fraud ring is a group of people working together to submit multiple fraudulent claims, often sharing providers or claimants.</p>
              </div>
              <div className="info-card">
                <h3>📊 How is Risk Calculated?</h3>
                <p>Risk scores combine factors like claim amount, claimant history, provider reputation, timing, and relationship patterns.</p>
              </div>
              <div className="info-card">
                <h3>🤖 How Does AI Help?</h3>
                <p>Our AI analyzes patterns, identifies anomalies, connects related claims, and provides insights on fraud indicators.</p>
              </div>
              <div className="info-card">
                <h3>📈 What are SHAP Values?</h3>
                <p>SHAP values show which features most influenced our fraud prediction. Longer bars mean more impact on the decision.</p>
              </div>
              <div className="info-card">
                <h3>💬 How Do I Use the Chatbot?</h3>
                <p>Click the AI Assistant button in the bottom right. Ask questions about fraud, claims, patterns, or system features.</p>
              </div>
              <div className="info-card">
                <h3>💡 Common Fraud Indicators</h3>
                <p>Multiple claims from same people, high amounts, unusual timing, provider relationships, mismatched information.</p>
              </div>
              <div className="info-card">
                <h3>📞 Support & Documentation</h3>
                <p>Check the project documentation files for detailed setup, API reference, and troubleshooting guides.</p>
              </div>
            </div>

            <div className="quick-stats">
              <h3>📊 Quick Statistics</h3>
              <div className="stats-grid">
                <div className="stat">
                  <div className="stat-value">{allClaims.length}</div>
                  <div className="stat-label">Total Claims</div>
                </div>
                <div className="stat">
                  <div className="stat-value">{allClaims.filter(c => c.is_fraud).length}</div>
                  <div className="stat-label">Fraudulent</div>
                </div>
                <div className="stat">
                  <div className="stat-value">{allClaims.filter(c => c.fraud_ring_detected).length}</div>
                  <div className="stat-label">Fraud Rings</div>
                </div>
                <div className="stat">
                  <div className="stat-value">${(allClaims.reduce((sum, c) => sum + c.claim_amount, 0) / 1000).toFixed(0)}k</div>
                  <div className="stat-label">Total Amount</div>
                </div>
              </div>
            </div>
          </div>
        )}
      </main>

      <footer className="footer">
        <p>🔍 Insurance Fraud Detection System v2.0 | Powered by AI & Gemini API</p>
        <p>© 2026 | Open Source | MIT License</p>
      </footer>

      {/* AI Chatbot Component */}
      <AIChatbot />
    </div>
  );
}

export default App;
