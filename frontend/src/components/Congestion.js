import React, { useState, useEffect } from 'react';
import {
  LineChart,
  Line,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
} from 'recharts';
import './Congestion.css';

function Congestion() {
  const trafficData = [
    { time: '08:00', vehicles: 45, level: 'Low' },
    { time: '09:00', vehicles: 72, level: 'Medium' },
    { time: '10:00', vehicles: 98, level: 'High' },
    { time: '11:00', vehicles: 65, level: 'Medium' },
    { time: '12:00', vehicles: 52, level: 'Low' },
    { time: '13:00', vehicles: 88, level: 'High' },
    { time: '14:00', vehicles: 75, level: 'Medium' },
  ];

  const intersectionData = [
    { name: 'Main St', congestion: 75, color: '#f59e0b' },
    { name: 'Bell Ave', congestion: 45, color: '#10b981' },
    { name: 'Park Rd', congestion: 90, color: '#ef4444' },
    { name: 'Center Ln', congestion: 60, color: '#f59e0b' },
  ];

  const congestionLevels = [
    { name: 'Low', value: 30, fill: '#10b981' },
    { name: 'Medium', value: 50, fill: '#f59e0b' },
    { name: 'High', value: 20, fill: '#ef4444' },
  ];

  return (
    <div className="congestion">
      <div className="congestion-header">
        <h2>Traffic Congestion Analytics</h2>
        <p>LSTM Prediction & Real-Time Monitoring</p>
      </div>

      <div className="charts-grid">
        {/* Traffic Trend Chart */}
        <div className="chart-card">
          <h3>Hourly Traffic Trend</h3>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={trafficData}>
              <CartesianGrid stroke="#e5e7eb" />
              <XAxis dataKey="time" stroke="#6b7280" />
              <YAxis stroke="#6b7280" />
              <Tooltip
                contentStyle={{
                  background: 'white',
                  border: '2px solid var(--primary)',
                  borderRadius: '8px',
                }}
              />
              <Legend />
              <Line
                type="monotone"
                dataKey="vehicles"
                stroke="var(--primary)"
                strokeWidth={2}
                dot={{ fill: 'var(--primary)', r: 5 }}
              />
            </LineChart>
          </ResponsiveContainer>
        </div>

        {/* Congestion Level Distribution */}
        <div className="chart-card">
          <h3>Congestion Distribution</h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={congestionLevels}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, value }) => `${name}: ${value}%`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
              >
                {congestionLevels.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={entry.fill} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>

        {/* Intersection Congestion */}
        <div className="chart-card full-width">
          <h3>Congestion by Intersection</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={intersectionData}>
              <CartesianGrid stroke="#e5e7eb" />
              <XAxis dataKey="name" stroke="#6b7280" />
              <YAxis stroke="#6b7280" />
              <Tooltip
                contentStyle={{
                  background: 'white',
                  border: '2px solid var(--primary)',
                  borderRadius: '8px',
                }}
              />
              <Bar dataKey="congestion" fill="var(--primary)" radius={[8, 8, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Intersection Details */}
      <div className="intersection-details">
        <h3>Intersection Congestion Levels</h3>
        <div className="intersection-grid">
          {intersectionData.map((intersection, idx) => (
            <div key={idx} className="intersection-card">
              <h4>{intersection.name}</h4>
              <div
                className="congestion-meter"
                style={{ backgroundColor: intersection.color }}
              >
                <span>{intersection.congestion}%</span>
              </div>
              <p className="congestion-status">
                {intersection.congestion < 50
                  ? '✅ Normal Flow'
                  : intersection.congestion < 80
                  ? '⚠️ Moderate Congestion'
                  : '🚨 Heavy Congestion'}
              </p>
            </div>
          ))}
        </div>
      </div>

      {/* Prediction Info */}
      <div className="prediction-card">
        <h3>📊 LSTM Prediction Model</h3>
        <p>
          Our LSTM model analyzes historical traffic patterns to predict future
          congestion levels with 92% accuracy. The model processes 10-hour windows
          of vehicle count data and generates 1-hour ahead predictions.
        </p>
        <div className="model-stats">
          <div className="model-stat">
            <span className="stat-label">Model Accuracy</span>
            <span className="stat-value">92%</span>
          </div>
          <div className="model-stat">
            <span className="stat-label">Training Epochs</span>
            <span className="stat-value">10</span>
          </div>
          <div className="model-stat">
            <span className="stat-label">Prediction Window</span>
            <span className="stat-value">1 Hour</span>
          </div>
          <div className="model-stat">
            <span className="stat-label">Last Updated</span>
            <span className="stat-value">2 min ago</span>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Congestion;
