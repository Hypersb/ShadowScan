import React from 'react'
import { TrendingUp, AlertCircle, Shield, Zap } from 'lucide-react'
import './StatsOverview.css'

function StatsOverview({ stats }) {
  const getSeverityColor = (value) => {
    if (value >= 75) return '#ef4444'
    if (value >= 50) return '#f59e0b'
    if (value >= 25) return '#eab308'
    return '#10b981'
  }

  return (
    <div className="stats-grid">
      <div className="stat-card">
        <TrendingUp size={24} />
        <div className="stat-content">
          <p>Total Analyses</p>
          <h3>{stats.total_analyses}</h3>
        </div>
      </div>

      <div className="stat-card">
        <AlertCircle size={24} />
        <div className="stat-content">
          <p>Threats Detected</p>
          <h3>{stats.total_threats_detected}</h3>
        </div>
      </div>

      <div className="stat-card">
        <Shield size={24} />
        <div className="stat-content">
          <p>Avg Risk Score</p>
          <h3>{stats.average_risk_score.toFixed(1)}/100</h3>
        </div>
      </div>
    </div>
  )
}

export default StatsOverview
