import React from 'react';
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Legend
} from 'recharts';
import './DeltaVChart.css';

function DeltaVChart({ deltaVData }) {
  if (!deltaVData) return <div>Loading delta-v data...</div>;

  // Convert m/s to km/s for better readability
  const chartData = [
    {
      name: 'Earth Escape',
      value: (deltaVData.earth_escape_ms || 0) / 1000,
      color: '#4a9eff'
    },
    {
      name: 'Hohmann Transfer',
      value: (deltaVData.hohmann_transfer_ms || 0) / 1000,
      color: '#00d4ff'
    },
    {
      name: 'Mars Capture',
      value: (deltaVData.mars_capture_ms || 0) / 1000,
      color: '#ff6b6b'
    }
  ];

  const totalDeltaV = chartData.reduce((sum, item) => sum + item.value, 0);

  const CustomTooltip = ({ active, payload }) => {
    if (active && payload && payload.length) {
      return (
        <div className="custom-tooltip">
          <p className="tooltip-label">{payload[0].name}</p>
          <p className="tooltip-value">
            {payload[0].value.toFixed(2)} km/s
          </p>
        </div>
      );
    }
    return null;
  };

  return (
    <div className="delta-v-chart">
      <h2>Delta-V Budget</h2>
      <p className="chart-description">
        Total mission delta-v requirement: <strong>{totalDeltaV.toFixed(2)} km/s</strong>
      </p>

      <div className="chart-container">
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={chartData} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(255, 255, 255, 0.1)" />
            <XAxis 
              dataKey="name" 
              stroke="#aaa"
              tick={{ fill: '#aaa', fontSize: 12 }}
            />
            <YAxis 
              label={{ value: 'ΔV (km/s)', angle: -90, position: 'insideLeft', fill: '#aaa' }}
              stroke="#aaa"
              tick={{ fill: '#aaa', fontSize: 12 }}
            />
            <Tooltip content={<CustomTooltip />} />
            <Bar 
              dataKey="value" 
              radius={[8, 8, 0, 0]}
              fill="#00d4ff"
            />
          </BarChart>
        </ResponsiveContainer>
      </div>

      <div className="delta-v-breakdown">
        <h3>Breakdown</h3>
        <div className="breakdown-list">
          {chartData.map((item, index) => (
            <div key={index} className="breakdown-item">
              <div 
                className="breakdown-color" 
                style={{ backgroundColor: item.color }}
              ></div>
              <span className="breakdown-label">{item.name}</span>
              <span className="breakdown-value">{item.value.toFixed(2)} km/s</span>
            </div>
          ))}
          <div className="breakdown-item total">
            <div className="breakdown-color" style={{ backgroundColor: '#00d4ff' }}></div>
            <span className="breakdown-label">Total Transit</span>
            <span className="breakdown-value">{totalDeltaV.toFixed(2)} km/s</span>
          </div>
        </div>
      </div>
    </div>
  );
}

export default DeltaVChart;
