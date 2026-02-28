import React, { useState, useEffect } from 'react';
import { healthCheck, getCongestionPrediction, addViolation } from '../services/api';
import './Dashboard.css';

function Dashboard() {
  const [systemStatus, setSystemStatus] = useState('checking');
  const [congestion, setCongestion] = useState(null);
  const [loading, setLoading] = useState(false);
  const [violations, setViolations] = useState([]);
  const [newPlate, setNewPlate] = useState('');
  const [newType, setNewType] = useState('red-light');

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 5000);
    return () => clearInterval(interval);
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      
      const health = await healthCheck();
      setSystemStatus('online');

      const prediction = await getCongestionPrediction();
      setCongestion(prediction.congestion);
    } catch (error) {
      setSystemStatus('offline');
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleAddViolation = async (e) => {
    e.preventDefault();
    if (!newPlate.trim()) return;

    try {
      const result = await addViolation(newPlate, newType);
      const violation = {
        id: violations.length + 1,
        plate: newPlate,
        type: newType,
        timestamp: new Date().toLocaleString(),
        fine: '1000',
      };
      setViolations([violation, ...violations]);
      setNewPlate('');
      setNewType('red-light');
    } catch (error) {
      console.error('Error adding violation:', error);
    }
  };

  const getCongestionColor = (level) => {
    switch (level) {
      case 'Low':
        return '#10b981';
      case 'Medium':
        return '#f59e0b';
      case 'High':
        return '#ef4444';
      default:
        return '#6b7280';
    }
  };

  return (
    <div className="dashboard">
      <div className="dashboard-grid">
        {/* System Status Card */}
        <div className="card status-card">
          <h2>System Status</h2>
          <div className="status-indicator">
            <div className={`status-dot ${systemStatus}`}></div>
            <span className="status-text">
              {systemStatus === 'online' ? '🟢 Online' : '🔴 Offline'}
            </span>
          </div>
          <p className="status-description">
            {systemStatus === 'online'
              ? 'System running smoothly'
              : 'Connection lost. Check backend.'}
          </p>
        </div>

        {/* Traffic Congestion Card */}
        <div className="card congestion-card">
          <h2>Current Congestion</h2>
          <div
            className="congestion-badge"
            style={{ backgroundColor: getCongestionColor(congestion) }}
          >
            {congestion || 'Loading...'}
          </div>
          <p className="congestion-label">Real-time Level</p>
        </div>

        {/* Violations Count Card */}
        <div className="card violation-count-card">
          <h2>Violations Today</h2>
          <div className="violation-count">{violations.length}</div>
          <p className="violation-label">Total Recorded</p>
        </div>

        {/* Quick Add Violation Form */}
        <div className="card form-card">
          <h2>Report Violation</h2>
          <form onSubmit={handleAddViolation}>
            <input
              type="text"
              placeholder="License Plate (e.g., ABC123)"
              value={newPlate}
              onChange={(e) => setNewPlate(e.target.value.toUpperCase())}
              required
            />
            <select value={newType} onChange={(e) => setNewType(e.target.value)}>
              <option value="red-light">🚨 Red Light</option>
              <option value="speeding">⚡ Speeding</option>
              <option value="parking">🅿️ Parking</option>
              <option value="other">📋 Other</option>
            </select>
            <button type="submit" disabled={loading}>
              {loading ? 'Saving...' : 'Report'}
            </button>
          </form>
        </div>
      </div>

      {/* Recent Violations Table */}
      {violations.length > 0 && (
        <div className="card violations-table-card">
          <h2>Recent Violations</h2>
          <table className="violations-table">
            <thead>
              <tr>
                <th>License Plate</th>
                <th>Type</th>
                <th>Fine</th>
                <th>Timestamp</th>
              </tr>
            </thead>
            <tbody>
              {violations.slice(0, 5).map((v) => (
                <tr key={v.id}>
                  <td className="plate">{v.plate}</td>
                  <td>
                    {v.type === 'red-light' && '🚨 Red Light'}
                    {v.type === 'speeding' && '⚡ Speeding'}
                    {v.type === 'parking' && '🅿️ Parking'}
                    {v.type === 'other' && '📋 Other'}
                  </td>
                  <td className="fine">₹{v.fine}</td>
                  <td>{v.timestamp}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      <button className="refresh-btn" onClick={fetchData} disabled={loading}>
        {loading ? '⏳ Refreshing...' : '🔄 Refresh'}
      </button>
    </div>
  );
}

export default Dashboard;
