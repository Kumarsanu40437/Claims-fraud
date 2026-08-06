import React, { useRef, useState, useEffect } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { OrbitControls, Points, PointMaterial } from '@react-three/drei';
import * as THREE from 'three';
import './Fraud3DVisualization.css';

const PointCloud = ({ points }) => {
  const ref = useRef();
  const [hovered, setHovered] = useState(null);
  const [tooltip, setTooltip] = useState(null);

  const positions = new Float32Array(points.flatMap(p => [p.x, p.y, p.z]));
  const colors = new Float32Array(
    points.flatMap(p => {
      const risk = p.risk;
      if (risk > 0.7) return [0.91, 0.30, 0.24]; // Red
      if (risk > 0.4) return [0.95, 0.77, 0.06]; // Yellow
      return [0.18, 0.80, 0.44]; // Green
    })
  );

  const handlePointerOver = (index) => (e) => {
    setHovered(index);
    const point = points[index];
    setTooltip({
      x: e.clientX,
      y: e.clientY,
      risk: (point.risk * 100).toFixed(1),
      id: point.id,
      amount: point.amount
    });
  };

  const handlePointerOut = () => {
    setHovered(null);
    setTooltip(null);
  };

  return (
    <>
      <Points
        ref={ref}
        positions={positions}
        stride={3}
        frustumCulled={false}
        onPointerOver={handlePointerOver(0)}
        onPointerOut={handlePointerOut}
      >
        <PointMaterial
          sizeAttenuation
          size={4}
          sizeRangeMin={0.5}
          sizeRangeMax={20}
          depthWrite={false}
          color={new THREE.Color(0x667eea)}
        />
        <bufferAttribute
          attach="attributes-color"
          array={colors}
          count={colors.length / 3}
          itemSize={3}
        />
      </Points>

      {tooltip && (
        <div
          className="point-tooltip"
          style={{
            left: `${tooltip.x}px`,
            top: `${tooltip.y - 30}px`
          }}
        >
          <div>Claim: {tooltip.id}</div>
          <div>Risk: {tooltip.risk}%</div>
          <div>Amount: ${tooltip.amount}</div>
        </div>
      )}
    </>
  );
};

const Fraud3DVisualization = () => {
  const [points, setPoints] = useState([]);

  useEffect(() => {
    const generatePoints = () => {
      const newPoints = [];
      for (let i = 0; i < 500; i++) {
        newPoints.push({
          x: (Math.random() - 0.5) * 400,
          y: (Math.random() - 0.5) * 400,
          z: (Math.random() - 0.5) * 400,
          risk: Math.random(),
          id: `CLM_${String(i).padStart(6, '0')}`,
          amount: (Math.random() * 50000 + 1000).toFixed(2)
        });
      }
      return newPoints;
    };
    setPoints(generatePoints());
  }, []);

  return (
    <div className="fraud-3d-container">
      <div className="fraud-3d-header">
        <h3>🎯 3D Fraud Risk Visualization</h3>
        <p>Interactive 3D point cloud - Drag to rotate, scroll to zoom, right-drag to pan</p>
      </div>
      <div className="fraud-3d-canvas-container">
        <Canvas camera={{ position: [0, 0, 300] }}>
          <ambientLight intensity={0.6} />
          <pointLight position={[10, 10, 10]} intensity={1} />
          {points.length > 0 && <PointCloud points={points} />}
          <OrbitControls
            autoRotate
            autoRotateSpeed={2}
            enableZoom
            enablePan
            enableRotate
          />
        </Canvas>
      </div>
      <div className="fraud-3d-legend">
        <div className="legend-item">
          <span className="legend-color" style={{ backgroundColor: '#2ecc71' }}></span>
          <span>Low Risk (&lt;40%)</span>
        </div>
        <div className="legend-item">
          <span className="legend-color" style={{ backgroundColor: '#f1c40f' }}></span>
          <span>Medium Risk (40-70%)</span>
        </div>
        <div className="legend-item">
          <span className="legend-color" style={{ backgroundColor: '#e74c3c' }}></span>
          <span>High Risk (&gt;70%)</span>
        </div>
      </div>
    </div>
  );
};

export default Fraud3DVisualization;
