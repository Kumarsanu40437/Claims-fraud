// Dummy Data Generator for Insurance Fraud Detection

const claimantNames = [
  'John Doe', 'Jane Smith', 'Robert Johnson', 'Maria Garcia', 'Michael Brown',
  'Sarah Davis', 'David Wilson', 'Lisa Anderson', 'James Martinez', 'Jennifer Taylor',
  'Christopher Lee', 'Patricia Thomas', 'Daniel Jackson', 'Barbara White', 'Matthew Harris',
  'Susan Martin', 'Mark Thompson', 'Dorothy Garcia', 'Donald Martinez', 'Carol Robinson'
];

const providers = [
  'ABC Repair Shop', 'XYZ Auto Repair', 'City Hospital', 'Main Street Clinic',
  'Downtown Medical Center', 'Advanced Diagnostics', 'Quick Fix Auto', 'Professional Repairs',
  'Elite Services', 'Standard Repair Center', 'Premium Auto Shop', 'Healthcare Plus',
  'Medical Associates', 'Family Clinic', 'General Repair'
];

const claimTypes = [
  'Vehicle Collision', 'Property Damage', 'Medical Treatment', 'Theft',
  'Water Damage', 'Fire Damage', 'Injury Claim', 'Equipment Damage'
];

function generateRandomId(prefix, index) {
  return `${prefix}_${String(index).padStart(5, '0')}`;
}

function generateRandomRisk() {
  return Math.random();
}

function getFraudRiskLevel(riskScore) {
  if (riskScore >= 0.7) return 'high';
  if (riskScore >= 0.4) return 'medium';
  return 'low';
}

function generateRelatedClaims(claimId, count = 3) {
  const claims = [];
  for (let i = 0; i < count; i++) {
    claims.push(generateRandomId('CLM', Math.floor(Math.random() * 1000)));
  }
  return claims;
}

function generateShapValues() {
  return {
    'Claim Amount': Math.random() * 0.3,
    'Provider History': Math.random() * 0.25,
    'Claimant History': Math.random() * 0.2,
    'Service Type': Math.random() * 0.15,
    'Timing Pattern': Math.random() * 0.1
  };
}

const DummyData = {
  generateDummyClaims(count = 100) {
    const claims = [];

    for (let i = 0; i < count; i++) {
      const fraudRisk = generateRandomRisk();
      const riskLevel = getFraudRiskLevel(fraudRisk);
      const isFraud = fraudRisk > 0.7;
      const ringDetected = isFraud && Math.random() > 0.4;

      const claim = {
        claim_id: generateRandomId('CLM', i + 1),
        claimant_name: claimantNames[Math.floor(Math.random() * claimantNames.length)],
        claim_amount: Math.floor(Math.random() * 50000) + 500,
        service_provider: providers[Math.floor(Math.random() * providers.length)],
        claim_type: claimTypes[Math.floor(Math.random() * claimTypes.length)],
        claim_date: new Date(Date.now() - Math.random() * 90 * 24 * 60 * 60 * 1000)
          .toISOString()
          .split('T')[0],
        fraud_risk: parseFloat(fraudRisk.toFixed(3)),
        fraud_risk_level: riskLevel,
        is_fraud: isFraud,
        fraud_ring_detected: ringDetected,
        related_claims: generateRelatedClaims(generateRandomId('CLM', i + 1)),
        shap_values: generateShapValues(),
        investigation_status: isFraud ? 'Under Review' : 'Approved',
        confidence_score: parseFloat((0.85 + Math.random() * 0.15).toFixed(3)),
        risk_factors: [
          'High claim amount',
          'Frequent claimant',
          'Provider flagged',
          'Unusual timing'
        ].filter(() => Math.random() > 0.5),
        network_connections: Math.floor(Math.random() * 10) + 1,
        leakage_estimate: Math.floor(Math.random() * 30000),
      };

      claims.push(claim);
    }

    return claims;
  },

  generateStatistics(claims) {
    const totalClaims = claims.length;
    const fraudClaims = claims.filter(c => c.is_fraud).length;
    const totalAmount = claims.reduce((sum, c) => sum + c.claim_amount, 0);
    const fraudAmount = claims
      .filter(c => c.is_fraud)
      .reduce((sum, c) => sum + c.claim_amount, 0);
    const ringsDetected = claims.filter(c => c.fraud_ring_detected).length;

    return {
      totalClaims,
      fraudClaims,
      fraudPercentage: parseFloat(((fraudClaims / totalClaims) * 100).toFixed(2)),
      totalAmount,
      fraudAmount,
      avgClaimAmount: parseFloat((totalAmount / totalClaims).toFixed(2)),
      ringsDetected,
      avgRiskScore: parseFloat((
        claims.reduce((sum, c) => sum + c.fraud_risk, 0) / totalClaims
      ).toFixed(3)),
    };
  },

  generateFraudTrend(claims) {
    const months = {};
    claims.forEach(claim => {
      const month = claim.claim_date.substring(0, 7);
      if (!months[month]) {
        months[month] = { total: 0, fraud: 0 };
      }
      months[month].total += 1;
      if (claim.is_fraud) months[month].fraud += 1;
    });

    return Object.entries(months)
      .sort()
      .map(([month, data]) => ({
        month,
        total: data.total,
        fraud: data.fraud,
        rate: parseFloat(((data.fraud / data.total) * 100).toFixed(2))
      }));
  },

  generateRiskDistribution(claims) {
    return {
      low: claims.filter(c => c.fraud_risk_level === 'low').length,
      medium: claims.filter(c => c.fraud_risk_level === 'medium').length,
      high: claims.filter(c => c.fraud_risk_level === 'high').length,
    };
  },

  generateProviderStats(claims) {
    const providerMap = {};
    claims.forEach(claim => {
      if (!providerMap[claim.service_provider]) {
        providerMap[claim.service_provider] = {
          name: claim.service_provider,
          claims: 0,
          fraud: 0,
          total_amount: 0,
          fraud_amount: 0
        };
      }
      providerMap[claim.service_provider].claims += 1;
      providerMap[claim.service_provider].total_amount += claim.claim_amount;
      if (claim.is_fraud) {
        providerMap[claim.service_provider].fraud += 1;
        providerMap[claim.service_provider].fraud_amount += claim.claim_amount;
      }
    });

    return Object.values(providerMap).sort((a, b) => b.claims - a.claims);
  }
};

export default DummyData;
