import React, { useState, useEffect } from 'react';
import './App.css';
import Dashboard from './components/Dashboard';
import ClaimDetails from './components/ClaimDetails';
import FraudAnalysis from './components/FraudAnalysis';
import FraudRingVisualizer from './components/FraudRingVisualizer';
import AIChatbot from './components/AIChatbot';
import TextAnalyzer from './components/TextAnalyzer';
import DummyData from './utils/dummyData';
import axios from 'axios';

function App() {
  const [currentPage, setCurrentPage] = useState('dashboard');
  const [claimId, setClaimId] = useState('');
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [allClaims, setAllClaims] = useState([]);
  const [darkMode, setDarkMode] = useState(false);

  const fetchClaims = async () => {
    try {
      const response = await axios.get(`${process.env.REACT_APP_API_URL || 'http://localhost:8000'}/api/claims`);
      setAllClaims(response.data);
    } catch (err) {
      console.error("Error fetching claims from backend, using dummy fallback:", err);
      const dummyClaims = DummyData.generateDummyClaims(100);
      setAllClaims(dummyClaims);
    }
  };

  useEffect(() => {
    fetchClaims();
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
      const response = await axios.post(`${process.env.REACT_APP_API_URL || 'http://localhost:8000'}/fraud-detection/analyze?claim_id=${claimId.trim()}`);
      const claim = allClaims.find(c => c.claim_id.toLowerCase() === claimId.trim().toLowerCase());
      setAnalysis({
        ...claim,
        ...response.data
      });
      setCurrentPage('analysis');
    } catch (err) {
      // Fallback to finding in local state if API fails
      const claim = allClaims.find(c => c.claim_id.toLowerCase() === claimId.trim().toLowerCase());
      if (claim) {
        setAnalysis(claim);
        setCurrentPage('analysis');
      } else {
        setError(err.response?.data?.detail || err.message || 'Claim not found');
      }
    } finally {
      setLoading(false);
    }
  };

  const handleSelectClaim = async (claim) => {
    setClaimId(claim.claim_id);
    setLoading(true);
    setError('');
    try {
      const response = await axios.post(`${process.env.REACT_APP_API_URL || 'http://localhost:8000'}/fraud-detection/analyze?claim_id=${claim.claim_id}`);
      setAnalysis({
        ...claim,
        ...response.data
      });
      setCurrentPage('analysis');
    } catch (err) {
      console.error("Error fetching claim details from API, using fallback:", err);
      setAnalysis(claim);
      setCurrentPage('analysis');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className={`app ${darkMode ? 'dark-mode' : ''}`}>
      <header className="header">
        <div className="header-content">
          <h1>Insurance Fraud Detection System</h1>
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
          Dashboard
        </button>
        <button
          className={`nav-button ${currentPage === 'analysis' ? 'active' : ''}`}
          onClick={() => setCurrentPage('analysis')}
          disabled={!analysis}
        >
          Analysis
        </button>
        <button
          className={`nav-button ${currentPage === 'search' ? 'active' : ''}`}
          onClick={() => setCurrentPage('search')}
        >
          Search
        </button>
        <button
          className={`nav-button ${currentPage === 'detective' ? 'active' : ''}`}
          onClick={() => setCurrentPage('detective')}
        >
          Smart Detective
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
            <h2>Search Claims</h2>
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
            {error && <div className="error-message">{error}</div>}

            <div className="recent-claims">
              <h3>Quick Access</h3>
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

        {currentPage === 'detective' && (
          <TextAnalyzer onClaimAdded={fetchClaims} />
        )}

        {currentPage === 'analysis' && analysis && (
          <div className="results">
            <h2>Claim Analysis: {analysis.claim_id}</h2>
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
      </main>

      <footer className="footer">
        <p>Insurance Fraud Detection System v2.0 | Powered by AI & Gemini API</p>
        <p>© 2026 | Open Source | MIT License</p>
      </footer>

      {/* AI Chatbot Component */}
      <AIChatbot />
    </div>
  );
}

export default App;
