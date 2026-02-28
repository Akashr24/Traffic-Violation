import React, { useState } from 'react';
import './Violations.css';

function Violations() {
  const [violations] = useState([
    {
      id: 1,
      plate: 'MH 02 AB 1234',
      type: 'Red Light',
      location: 'Main St & Bell Ave',
      fine: 1000,
      date: '2026-02-20',
      time: '10:23:45',
      status: 'Pending',
    },
    {
      id: 2,
      plate: 'KA 05 CD 5678',
      type: 'Speeding',
      location: 'Park Rd',
      fine: 1500,
      date: '2026-02-20',
      time: '09:15:30',
      status: 'Paid',
    },
    {
      id: 3,
      plate: 'DL 08 EF 9012',
      type: 'Wrong Parking',
      location: 'Center Ln',
      fine: 500,
      date: '2026-02-19',
      time: '14:45:20',
      status: 'Pending',
    },
    {
      id: 4,
      plate: 'TN 02 GH 3456',
      type: 'Red Light',
      location: 'Main St & Park Rd',
      fine: 1000,
      date: '2026-02-19',
      time: '11:30:15',
      status: 'Appealed',
    },
    {
      id: 5,
      plate: 'RJ 14 IJ 7890',
      type: 'Speeding',
      location: 'Highway 101',
      fine: 2000,
      date: '2026-02-18',
      time: '16:22:45',
      status: 'Paid',
    },
  ]);

  const getStatusColor = (status) => {
    switch (status) {
      case 'Pending':
        return '#f59e0b';
      case 'Paid':
        return '#10b981';
      case 'Appealed':
        return '#3b82f6';
      default:
        return '#6b7280';
    }
  };

  const getViolationIcon = (type) => {
    switch (type) {
      case 'Red Light':
        return '🚨';
      case 'Speeding':
        return '⚡';
      case 'Wrong Parking':
        return '🅿️';
      default:
        return '📋';
    }
  };

  const stats = [
    {
      label: 'Total Violations',
      value: violations.length,
      color: '#ef4444',
    },
    {
      label: 'Pending Fines',
      value: violations.filter((v) => v.status === 'Pending').length,
      color: '#f59e0b',
    },
    {
      label: 'Paid Fines',
      value: violations.filter((v) => v.status === 'Paid').length,
      color: '#10b981',
    },
    {
      label: 'Total Revenue',
      value: `₹${violations.reduce((sum, v) => sum + v.fine, 0)}`,
      color: '#667eea',
    },
  ];

  return (
    <div className="violations">
      <div className="violations-header">
        <h2>Traffic Violations Record</h2>
        <p>Complete violation history and fine management</p>
      </div>

      <div className="violations-stats">
        {stats.map((stat, idx) => (
          <div key={idx} className="stat-card" style={{ borderLeftColor: stat.color }}>
            <span className="stat-label">{stat.label}</span>
            <span className="stat-value" style={{ color: stat.color }}>
              {stat.value}
            </span>
          </div>
        ))}
      </div>

      <div className="violations-table-container">
        <h3>Violation Records</h3>
        <div className="table-wrapper">
          <table className="violations-table">
            <thead>
              <tr>
                <th>License Plate</th>
                <th>Violation Type</th>
                <th>Location</th>
                <th>Date & Time</th>
                <th>Fine Amount</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {violations.map((violation) => (
                <tr key={violation.id} className={`status-${violation.status.toLowerCase()}`}>
                  <td className="plate-cell">
                    <span className="plate">{violation.plate}</span>
                  </td>
                  <td>
                    <span className="violation-badge">
                      {getViolationIcon(violation.type)} {violation.type}
                    </span>
                  </td>
                  <td>{violation.location}</td>
                  <td className="datetime-cell">
                    <div>{violation.date}</div>
                    <div className="time">{violation.time}</div>
                  </td>
                  <td className="fine-cell">₹{violation.fine}</td>
                  <td>
                    <span
                      className="status-badge"
                      style={{ backgroundColor: getStatusColor(violation.status) }}
                    >
                      {violation.status}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <div className="violation-insights">
        <div className="insight-card">
          <h4>🚨 Most Common Violations</h4>
          <ul>
            <li>Red Light Crossing: 45%</li>
            <li>Speeding: 35%</li>
            <li>Wrong Parking: 15%</li>
            <li>Other: 5%</li>
          </ul>
        </div>

        <div className="insight-card">
          <h4>🕐 Peak Violation Hours</h4>
          <ul>
            <li>08:00-10:00: Morning Rush (High)</li>
            <li>12:00-14:00: Midday (Medium)</li>
            <li>16:00-18:00: Evening Rush (High)</li>
            <li>20:00-22:00: Night (Low)</li>
          </ul>
        </div>

        <div className="insight-card">
          <h4>📍 Hotspot Intersections</h4>
          <ul>
            <li>Main St & Bell Ave: 120 violations</li>
            <li>Park Rd: 95 violations</li>
            <li>Center Ln: 78 violations</li>
            <li>Highway 101: 65 violations</li>
          </ul>
        </div>
      </div>
    </div>
  );
}

export default Violations;
