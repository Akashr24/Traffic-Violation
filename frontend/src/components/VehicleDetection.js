import React, { useState, useEffect } from 'react';
import './VehicleDetection.css';

function VehicleDetection() {
  const [detections, setDetections] = useState([
    { id: 1, type: 'Car', time: '10:23:45', confidence: 0.98 },
    { id: 2, type: 'Bus', time: '10:23:42', confidence: 0.96 },
    { id: 3, type: 'Truck', time: '10:23:35', confidence: 0.94 },
    { id: 4, type: 'Motorcycle', time: '10:23:28', confidence: 0.92 },
    { id: 5, type: 'Car', time: '10:23:15', confidence: 0.97 },
  ]);

  const vehicleIcons = {
    Car: '🚗',
    Bus: '🚌',
    Truck: '🚚',
    Motorcycle: '🏍️',
  };

  const getConfidenceColor = (confidence) => {
    if (confidence > 0.95) return '#10b981';
    if (confidence > 0.90) return '#f59e0b';
    return '#ef4444';
  };

  return (
    <div className="vehicle-detection">
      <div className="detection-header">
        <h2>Real-Time Vehicle Detection</h2>
        <p>YOLO v8 Detection Feed</p>
      </div>

      <div className="detection-stats">
        <div className="stat-item">
          <span className="stat-label">Total Detections</span>
          <span className="stat-value">{detections.length}</span>
        </div>
        <div className="stat-item">
          <span className="stat-label">Car</span>
          <span className="stat-value">{detections.filter(d => d.type === 'Car').length}</span>
        </div>
        <div className="stat-item">
          <span className="stat-label">Bus</span>
          <span className="stat-value">{detections.filter(d => d.type === 'Bus').length}</span>
        </div>
        <div className="stat-item">
          <span className="stat-label">Truck</span>
          <span className="stat-value">{detections.filter(d => d.type === 'Truck').length}</span>
        </div>
      </div>

      <div className="detections-container">
        <h3>Detection Timeline</h3>
        <div className="detections-list">
          {detections.map((detection) => (
            <div key={detection.id} className="detection-item">
              <div className="detection-icon">
                {vehicleIcons[detection.type] || '🚗'}
              </div>
              <div className="detection-info">
                <h4>{detection.type}</h4>
                <p className="detection-time">{detection.time}</p>
              </div>
              <div className="detection-confidence">
                <div className="confidence-bar">
                  <div
                    className="confidence-fill"
                    style={{
                      width: `${detection.confidence * 100}%`,
                      backgroundColor: getConfidenceColor(detection.confidence),
                    }}
                  ></div>
                </div>
                <span className="confidence-text">
                  {(detection.confidence * 100).toFixed(1)}%
                </span>
              </div>
            </div>
          ))}
        </div>
      </div>

      <div className="video-feed">
        <h3>Live Feed Preview</h3>
        <div className="video-placeholder">
          <p>🎥 Video Stream</p>
          <p className="video-note">Connect to backend camera feed</p>
        </div>
      </div>
    </div>
  );
}

export default VehicleDetection;
