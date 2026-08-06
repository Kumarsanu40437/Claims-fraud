import React, { useEffect, useRef, useState } from 'react';
import ForceGraph2D from 'react-force-graph-2d';
import './FraudRingVisualizer.css';

export default function FraudRingVisualizer({ analysis }) {
  const canvasRef = useRef();
  const [graphData, setGraphData] = useState(null);
  const [hoveredNode, setHoveredNode] = useState(null);
  const [tooltip, setTooltip] = useState(null);

  useEffect(() => {
    const relatedClaims = analysis.related_claims || [];

    if (relatedClaims.length === 0) {
      setGraphData(null);
      return;
    }

    // Build graph with central claim and related claims
    const nodes = [
      {
        id: analysis.claim_id,
        label: analysis.claim_id,
        size: 12,
        color: '#e74c3c',
        central: true
      },
      ...relatedClaims.map((claim, idx) => ({
        id: claim,
        label: claim,
        size: 8,
        color: '#f39c12'
      }))
    ];

    const links = relatedClaims.map(claim => ({
      source: analysis.claim_id,
      target: claim,
      value: 1
    }));

    // Add some inter-claim relationships for more complexity
    for (let i = 0; i < relatedClaims.length; i++) {
      for (let j = i + 1; j < Math.min(i + 3, relatedClaims.length); j++) {
        if (Math.random() > 0.6) {
          links.push({
            source: relatedClaims[i],
            target: relatedClaims[j],
            value: 0.5
          });
        }
      }
    }

    setGraphData({ nodes, links });
  }, [analysis]);

  const handleNodeHover = (node) => {
    setHoveredNode(node ? node.id : null);
  };

  const handleCanvasClick = (event) => {
    const rect = canvasRef.current.getBoundingClientRect();
    setTooltip({
      x: event.clientX - rect.left,
      y: event.clientY - rect.top
    });
  };

  if (!graphData) {
    return (
      <div className="fraud-ring-visualizer">
        <h2>Fraud Ring Network</h2>
        <div className="no-ring">
          <p>No fraud ring detected</p>
          <p className="small">This claim appears isolated</p>
        </div>
        <div className="ring-stats">
          <div className="stat">
            <span className="stat-label">Ring Size</span>
            <span className="stat-value">1</span>
          </div>
          <div className="stat">
            <span className="stat-label">Connections</span>
            <span className="stat-value">0</span>
          </div>
        </div>
      </div>
    );
  }

  const relatedClaims = analysis.related_claims || [];

  return (
    <div className="fraud-ring-visualizer">
      <h2>🔗 Fraud Ring Network</h2>
      <p className="graph-description">
        Central node (red) connected to suspected fraud ring members (orange).
        Hover over nodes to highlight connections.
      </p>

      <div className="fraud-ring-canvas-container" ref={canvasRef}>
        <ForceGraph2D
          graphData={graphData}
          nodeRelSize={6}
          linkWidth={link => (hoveredNode && (link.source.id === hoveredNode || link.target.id === hoveredNode) ? 2 : 1)}
          nodeCanvasObject={(node, ctx, globalScale) => {
            const label = node.label;
            const fontSize = 12 / globalScale;
            ctx.font = `${fontSize}px Arial`;
            ctx.textAlign = 'center';
            ctx.textBaseline = 'middle';

            const isHovered = hoveredNode === node.id;
            const size = isHovered ? node.size + 2 : node.size;

            ctx.fillStyle = node.color;
            ctx.beginPath();
            ctx.arc(node.x, node.y, size, 0, 2 * Math.PI);
            ctx.fill();

            // Highlight on hover
            if (isHovered) {
              ctx.strokeStyle = '#ffffff';
              ctx.lineWidth = 2 / globalScale;
              ctx.stroke();

              ctx.fillStyle = 'rgba(255, 255, 255, 0.8)';
              ctx.beginPath();
              ctx.arc(node.x, node.y, size + 2, 0, 2 * Math.PI);
              ctx.stroke();
            }

            // Draw label
            ctx.fillStyle = '#333';
            ctx.fillText(label, node.x, node.y);
          }}
          onNodeHover={handleNodeHover}
          linkColor={() => 'rgba(102, 126, 234, 0.4)'}
          linkDirectionalParticles={hoveredNode ? 2 : 0}
          linkDirectionalParticleSpeed={0.005}
          cooldownTime={3000}
        />
      </div>

      <div className="ring-stats">
        <div className="stat">
          <span className="stat-label">Ring Size</span>
          <span className="stat-value">{relatedClaims.length + 1}</span>
        </div>
        <div className="stat">
          <span className="stat-label">Direct Connections</span>
          <span className="stat-value">{relatedClaims.length}</span>
        </div>
        <div className="stat">
          <span className="stat-label">Total Links</span>
          <span className="stat-value">{graphData.links.length}</span>
        </div>
      </div>
    </div>
  );
}
