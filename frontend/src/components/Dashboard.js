import React, { useMemo, useState } from 'react';
import {
  BarChart,
  Bar,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell
} from 'recharts';
import DummyData from '../utils/dummyData';
import './Dashboard.css';

function Dashboard({ claims, onSelectClaim }) {
  const [selectedFilter, setSelectedFilter] = useState('all');

  const statistics = useMemo(() => DummyData.generateStatistics(claims), [claims]);
  const trend = useMemo(() => DummyData.generateFraudTrend(claims), [claims]);
  const riskDistribution = useMemo(() => DummyData.generateRiskDistribution(claims), [claims]);
  const providerStats = useMemo(() => DummyData.generateProviderStats(claims), [claims]);

  const filteredClaims = useMemo(() => {
    switch (selectedFilter) {
      case 'fraud':
        return claims.filter(c => c.is_fraud);
      case 'high-risk':
        return claims.filter(c => c.fraud_risk_level === 'high');
      case 'rings':
        return claims.filter(c => c.fraud_ring_detected);
      default:
        return claims;
    }
  }, [claims, selectedFilter]);

  // Prepare risk distribution data for pie chart
  const riskDistributionData = [
    { name: 'Low Risk', value: riskDistribution.low, color: '#2ecc71' },
    { name: 'Medium Risk', value: riskDistribution.medium, color: '#f1c40f' },
    { name: 'High Risk', value: riskDistribution.high, color: '#e74c3c' }
  ];

  // Prepare trend data for line/bar chart
  const trendData = trend.slice(-6).map(item => ({
    month: item.month,
    fraud: item.fraud,
    safe: item.total - item.fraud,
    total: item.total,
    fraudRate: item.total > 0 ? ((item.fraud / item.total) * 100).toFixed(1) : 0
  }));

  // Prepare provider data for top 10
  const topProviders = providerStats.slice(0, 10).map(provider => ({
    name: provider.name,
    claims: provider.claims,
    fraudRate: provider.claims > 0 ? ((provider.fraud / provider.claims) * 100).toFixed(1) : 0,
    total_amount: provider.total_amount
  }));

  const CustomTooltip = ({ active, payload }) => {
    if (active && payload && payload.length) {
      return (
        <div className="custom-tooltip">
          {payload.map((entry, index) => (
            <div key={index} style={{ color: entry.color }}>
              {entry.name}: {entry.value.toLocaleString()}
            </div>
          ))}
        </div>
      );
    }
    return null;
  };

  return (
    <div className="dashboard">
      <h2>📊 Dashboard Overview</h2>

      {/* Key Metrics */}
      <div className="metrics-grid">
        <MetricCard
          title="Total Claims"
          value={statistics.totalClaims}
          icon="📋"
          color="#667eea"
        />
        <MetricCard
          title="Fraud Detected"
          value={statistics.fraudClaims}
          subtitle={`${statistics.fraudPercentage}%`}
          icon="⚠️"
          color="#e74c3c"
        />
        <MetricCard
          title="Fraud Rings"
          value={statistics.ringsDetected}
          icon="🔗"
          color="#f39c12"
        />
        <MetricCard
          title="Avg Risk Score"
          value={statistics.avgRiskScore.toFixed(3)}
          icon="📊"
          color="#9b59b6"
        />
      </div>

      {/* Charts */}
      <div className="charts-grid">
        {/* Risk Distribution - Pie Chart */}
        <div className="chart-card">
          <h3>🎯 Risk Distribution</h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={riskDistributionData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, value, percent }) => `${name}: ${value} (${(percent * 100).toFixed(0)}%)`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
              >
                {riskDistributionData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={entry.color} />
                ))}
              </Pie>
              <Tooltip formatter={(value) => value.toLocaleString()} />
            </PieChart>
          </ResponsiveContainer>
        </div>

        {/* Fraud Trend - Stacked Bar Chart */}
        <div className="chart-card">
          <h3>📈 Fraud Trend (by Month)</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={trendData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
              <XAxis dataKey="month" />
              <YAxis />
              <Tooltip content={<CustomTooltip />} />
              <Legend />
              <Bar dataKey="fraud" fill="#e74c3c" name="Fraud Claims" radius={[8, 8, 0, 0]} />
              <Bar dataKey="safe" fill="#2ecc71" name="Safe Claims" radius={[8, 8, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Provider Statistics */}
      <div className="provider-stats">
        <h3>🏢 Provider Analysis (Top 10)</h3>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={topProviders}>
            <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
            <XAxis dataKey="name" angle={-45} textAnchor="end" height={100} />
            <YAxis yAxisId="left" label={{ value: 'Claims', angle: -90, position: 'insideLeft' }} />
            <YAxis yAxisId="right" orientation="right" label={{ value: 'Fraud Rate (%)', angle: 90, position: 'insideRight' }} />
            <Tooltip content={<CustomTooltip />} />
            <Legend />
            <Bar yAxisId="left" dataKey="claims" fill="#667eea" name="Claims" radius={[8, 8, 0, 0]} />
            <Bar yAxisId="right" dataKey="fraudRate" fill="#e74c3c" name="Fraud Rate (%)" radius={[8, 8, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* Filter & List */}
      <div className="claims-section">
        <h3>📋 Claims List</h3>
        <div className="filter-buttons">
          <button
            className={`filter-btn ${selectedFilter === 'all' ? 'active' : ''}`}
            onClick={() => setSelectedFilter('all')}
          >
            All ({claims.length})
          </button>
          <button
            className={`filter-btn ${selectedFilter === 'fraud' ? 'active' : ''}`}
            onClick={() => setSelectedFilter('fraud')}
          >
            Fraud ({claims.filter(c => c.is_fraud).length})
          </button>
          <button
            className={`filter-btn ${selectedFilter === 'high-risk' ? 'active' : ''}`}
            onClick={() => setSelectedFilter('high-risk')}
          >
            High Risk ({claims.filter(c => c.fraud_risk_level === 'high').length})
          </button>
          <button
            className={`filter-btn ${selectedFilter === 'rings' ? 'active' : ''}`}
            onClick={() => setSelectedFilter('rings')}
          >
            Rings ({claims.filter(c => c.fraud_ring_detected).length})
          </button>
        </div>

        <div className="claims-table">
          <div className="table-header">
            <div className="col-id">Claim ID</div>
            <div className="col-amount">Amount</div>
            <div className="col-risk">Risk</div>
            <div className="col-status">Status</div>
          </div>
          {filteredClaims.slice(0, 10).map((claim, idx) => (
            <div
              key={idx}
              className={`table-row ${claim.is_fraud ? 'fraud' : ''}`}
              onClick={() => onSelectClaim && onSelectClaim(claim)}
              style={{ cursor: 'pointer' }}
            >
              <div className="col-id">{claim.claim_id}</div>
              <div className="col-amount">${claim.claim_amount.toLocaleString()}</div>
              <div className="col-risk">
                <span className={`risk-badge ${claim.fraud_risk_level}`}>
                  {claim.fraud_risk_level}
                </span>
              </div>
              <div className="col-status">
                {claim.is_fraud ? '⚠️ Fraud' : '✓ Safe'}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

function MetricCard({ title, value, subtitle, icon, color }) {
  return (
    <div className="metric-card" style={{ borderLeftColor: color }}>
      <div className="metric-icon">{icon}</div>
      <div className="metric-content">
        <div className="metric-title">{title}</div>
        <div className="metric-value">{value}</div>
        {subtitle && <div className="metric-subtitle">{subtitle}</div>}
      </div>
    </div>
  );
}

export default Dashboard;
