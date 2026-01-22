import React from 'react';
import './LaunchWindows.css';

function LaunchWindows({ windows }) {
  const formatDate = (dateString) => {
    if (!dateString) return 'N/A';
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', { 
      year: 'numeric', 
      month: 'short', 
      day: 'numeric' 
    });
  };

  const formatNumber = (num, decimals = 1) => {
    return typeof num === 'number' ? num.toFixed(decimals) : 'N/A';
  };

  return (
    <div className="launch-windows">
      <h2>Optimal Launch Windows</h2>
      <p className="description">
        Launch windows occur approximately every 26 months when Earth and Mars are 
        properly aligned for efficient Hohmann transfer orbits.
      </p>

      <div className="windows-list">
        {windows.map((window, index) => (
          <div key={index} className="window-card">
            <div className="window-header">
              <span className="window-number">#{index + 1}</span>
              <span className="window-status">
                {index === 0 ? 'Next Window' : 'Future Window'}
              </span>
            </div>
            
            <div className="window-dates">
              <div className="date-item">
                <span className="date-label">Launch:</span>
                <span className="date-value">{formatDate(window.launch_date)}</span>
              </div>
              <div className="date-item">
                <span className="date-label">Arrival:</span>
                <span className="date-value">{formatDate(window.arrival_date)}</span>
              </div>
            </div>

            <div className="window-metrics">
              <div className="metric">
                <span className="metric-label">Transfer Time</span>
                <span className="metric-value">
                  {formatNumber(window.transfer_time_days)} days
                </span>
              </div>
              <div className="metric">
                <span className="metric-label">Total ΔV</span>
                <span className="metric-value">
                  {formatNumber(window.total_delta_v / 1000, 2)} km/s
                </span>
              </div>
              <div className="metric">
                <span className="metric-label">Phase Angle</span>
                <span className="metric-value">
                  {formatNumber(window.phase_angle_deg)}°
                </span>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default LaunchWindows;
