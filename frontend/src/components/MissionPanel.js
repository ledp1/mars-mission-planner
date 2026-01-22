import React from 'react';
import './MissionPanel.css';

function MissionPanel({ missionData }) {
  if (!missionData) return <div>Loading mission data...</div>;

  const formatNumber = (num, decimals = 2) => {
    return typeof num === 'number' ? num.toFixed(decimals) : 'N/A';
  };

  const formatLargeNumber = (num) => {
    if (typeof num !== 'number') return 'N/A';
    if (num >= 1000) {
      return (num / 1000).toFixed(2) + ' km/s';
    }
    return num.toFixed(2) + ' m/s';
  };

  return (
    <div className="mission-panel">
      <h2>Mission Overview</h2>

      <div className="mission-section">
        <h3>Transfer Orbit</h3>
        <div className="info-grid">
          <div className="info-item">
            <span className="label">Semi-major Axis:</span>
            <span className="value">{formatNumber(missionData.transfer?.semi_major_axis_au)} AU</span>
          </div>
          <div className="info-item">
            <span className="label">Transfer Time:</span>
            <span className="value">{formatNumber(missionData.transfer?.transfer_time_days)} days</span>
          </div>
          <div className="info-item">
            <span className="label">Departure Velocity:</span>
            <span className="value">{formatLargeNumber(missionData.transfer?.departure_velocity_ms)}</span>
          </div>
          <div className="info-item">
            <span className="label">Arrival Velocity:</span>
            <span className="value">{formatLargeNumber(missionData.transfer?.arrival_velocity_ms)}</span>
          </div>
        </div>
      </div>

      <div className="mission-section">
        <h3>Delta-V Budget</h3>
        <div className="info-grid">
          <div className="info-item">
            <span className="label">Earth Escape:</span>
            <span className="value">{formatLargeNumber(missionData.delta_v?.earth_escape_ms)}</span>
          </div>
          <div className="info-item">
            <span className="label">Hohmann Transfer:</span>
            <span className="value">{formatLargeNumber(missionData.delta_v?.hohmann_transfer_ms)}</span>
          </div>
          <div className="info-item">
            <span className="label">Mars Capture:</span>
            <span className="value">{formatLargeNumber(missionData.delta_v?.mars_capture_ms)}</span>
          </div>
          <div className="info-item highlight">
            <span className="label">Total Transit:</span>
            <span className="value">{formatLargeNumber(missionData.delta_v?.total_transit_ms)}</span>
          </div>
        </div>
      </div>

      <div className="mission-section">
        <h3>Launch Window</h3>
        <div className="info-grid">
          <div className="info-item">
            <span className="label">Phase Angle:</span>
            <span className="value">{formatNumber(missionData.launch_window?.phase_angle_deg)}°</span>
          </div>
          <div className="info-item">
            <span className="label">Synodic Period:</span>
            <span className="value">{formatNumber(missionData.launch_window?.synodic_period_days)} days</span>
          </div>
        </div>
        <div className="info-note">
          <p>Optimal launch windows occur approximately every {Math.round(missionData.launch_window?.synodic_period_days / 30)} months when Earth and Mars are properly aligned.</p>
        </div>
      </div>

      <div className="mission-section">
        <h3>Mission Timeline</h3>
        <div className="timeline">
          <div className="timeline-item">
            <div className="timeline-marker"></div>
            <div className="timeline-content">
              <strong>Launch</strong>
              <span>Day 0</span>
            </div>
          </div>
          <div className="timeline-item">
            <div className="timeline-marker"></div>
            <div className="timeline-content">
              <strong>Mid-Course</strong>
              <span>~{Math.round(missionData.transfer?.transfer_time_days / 2)} days</span>
            </div>
          </div>
          <div className="timeline-item">
            <div className="timeline-marker"></div>
            <div className="timeline-content">
              <strong>Mars Arrival</strong>
              <span>~{Math.round(missionData.transfer?.transfer_time_days)} days</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default MissionPanel;
