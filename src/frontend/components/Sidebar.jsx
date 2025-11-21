import React from 'react'
import './Sidebar.css'

function Sidebar({ currentView, setCurrentView }) {
  return (
    <sidebar className="sidebar">
      <div className="logo">
        <h1>🔍</h1>
        <p>ShadowScan</p>
      </div>

      <nav className="nav">
        <button
          className={`nav-item ${currentView === 'dashboard' ? 'active' : ''}`}
          onClick={() => setCurrentView('dashboard')}
        >
          📊 Dashboard
        </button>
        <button
          className={`nav-item ${currentView === 'analysis' ? 'active' : ''}`}
          onClick={() => setCurrentView('analysis')}
        >
          🔬 Analysis
        </button>
        <button
          className={`nav-item ${currentView === 'history' ? 'active' : ''}`}
          onClick={() => setCurrentView('history')}
        >
          📜 History
        </button>
      </nav>

      <div className="sidebar-footer">
        <p>v2.0.0</p>
      </div>
    </sidebar>
  )
}

export default Sidebar
