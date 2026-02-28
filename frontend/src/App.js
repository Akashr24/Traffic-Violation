import React, { useState, useEffect } from 'react';
import Dashboard from './components/Dashboard';
import VehicleDetection from './components/VehicleDetection';
import Congestion from './components/Congestion';
import Violations from './components/Violations';
import RAGChat from './components/RAGChat';
import './App.css';

function App() {
  const [activeTab, setActiveTab] = useState('dashboard');

  return (
    <div className="app-container">
      <header className="app-header">
        <div className="header-content">
          <h1>🚦 Smart Traffic AI System</h1>
          <p>Real-time Violation Monitoring & Prediction</p>
        </div>
      </header>

      <nav className="app-nav">
        <button
          className={`nav-btn ${activeTab === 'dashboard' ? 'active' : ''}`}
          onClick={() => setActiveTab('dashboard')}
        >
          📊 Dashboard
        </button>
        <button
          className={`nav-btn ${activeTab === 'detection' ? 'active' : ''}`}
          onClick={() => setActiveTab('detection')}
        >
          🚗 Detections
        </button>
        <button
          className={`nav-btn ${activeTab === 'congestion' ? 'active' : ''}`}
          onClick={() => setActiveTab('congestion')}
        >
          📈 Congestion
        </button>
        <button
          className={`nav-btn ${activeTab === 'violations' ? 'active' : ''}`}
          onClick={() => setActiveTab('violations')}
        >
          ⚠️ Violations
        </button>
        <button
          className={`nav-btn ${activeTab === 'chat' ? 'active' : ''}`}
          onClick={() => setActiveTab('chat')}
        >
          💬 AI Chat
        </button>
      </nav>

      <main className="app-main">
        {activeTab === 'dashboard' && <Dashboard />}
        {activeTab === 'detection' && <VehicleDetection />}
        {activeTab === 'congestion' && <Congestion />}
        {activeTab === 'violations' && <Violations />}
        {activeTab === 'chat' && <RAGChat />}
      </main>

      <footer className="app-footer">
        <p>© 2026 AI Smart Traffic System | Powered by YOLO + LSTM + GenAI</p>
      </footer>
    </div>
  );
}

export default App;
