import React, { useState, useEffect } from 'react';
import './App.css';
import Scene3D from './components/Scene3D';
import MissionPanel from './components/MissionPanel';
import LaunchWindows from './components/LaunchWindows';
import DeltaVChart from './components/DeltaVChart';

const API_BASE_URL = 'http://localhost:5000/api';

function App() {
  const [missionData, setMissionData] = useState(null);
  const [trajectoryData, setTrajectoryData] = useState(null);
  const [launchWindows, setLaunchWindows] = useState([]);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState('mission');

  useEffect(() => {
    loadInitialData();
  }, []);

  const loadInitialData = async () => {
    try {
      setLoading(true);
      
      // Load mission plan
      const missionResponse = await fetch(`${API_BASE_URL}/mission/plan`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ include_landing: false })
      });
      const mission = await missionResponse.json();
      setMissionData(mission);

      // Load trajectory
      const trajectoryResponse = await fetch(`${API_BASE_URL}/mission/trajectory`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ num_points: 200 })
      });
      const trajectory = await trajectoryResponse.json();
      setTrajectoryData(trajectory);

      // Load launch windows
      const windowsResponse = await fetch(`${API_BASE_URL}/mission/launch-windows?count=5`);
      const windows = await windowsResponse.json();
      setLaunchWindows(windows.windows);

    } catch (error) {
      console.error('Error loading data:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="loading-screen">
        <div className="loading-spinner"></div>
        <p>Loading mission data...</p>
      </div>
    );
  }

  return (
    <div className="app">
      <header className="app-header">
        <h1>🚀 Mars Mission Planner</h1>
        <p>Plan and visualize Earth-Mars transfer missions</p>
      </header>

      <div className="app-content">
        <div className="main-visualization">
          <Scene3D 
            trajectory={trajectoryData?.trajectory}
            earthPosition={trajectoryData?.earth_position}
            marsPosition={trajectoryData?.mars_position}
          />
        </div>

        <div className="control-panel">
          <div className="tabs">
            <button 
              className={activeTab === 'mission' ? 'active' : ''}
              onClick={() => setActiveTab('mission')}
            >
              Mission Plan
            </button>
            <button 
              className={activeTab === 'windows' ? 'active' : ''}
              onClick={() => setActiveTab('windows')}
            >
              Launch Windows
            </button>
            <button 
              className={activeTab === 'delta-v' ? 'active' : ''}
              onClick={() => setActiveTab('delta-v')}
            >
              Delta-V Budget
            </button>
          </div>

          <div className="tab-content">
            {activeTab === 'mission' && missionData && (
              <MissionPanel missionData={missionData} />
            )}
            {activeTab === 'windows' && (
              <LaunchWindows windows={launchWindows} />
            )}
            {activeTab === 'delta-v' && missionData && (
              <DeltaVChart deltaVData={missionData.delta_v} />
            )}
          </div>
        </div>
      </div>

      <footer className="app-footer">
        <p>Built for SpaceX portfolio demonstration • Orbital mechanics calculations</p>
      </footer>
    </div>
  );
}

export default App;
