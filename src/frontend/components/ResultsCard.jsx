import React from 'react'
import { AlertTriangle, CheckCircle2, AlertCircle } from 'lucide-react'
import './ResultsCard.css'

function ResultsCard({ data }) {
  const getSeverityIcon = (severity) => {
    if (severity === 'CRITICAL') return <AlertTriangle size={24} />
    if (severity === 'HIGH') return <AlertCircle size={24} />
    return <CheckCircle2 size={24} />
  }

  const getSeverityClass = (severity) => {
    return `severity-${severity.toLowerCase()}`
  }

  return (
    <div className="results-card">
      <div className="results-header">
        <h2>Analysis Results</h2>
        <div className={`severity-badge ${getSeverityClass(data.severity)}`}>
          {getSeverityIcon(data.severity)}
          <span>{data.severity}</span>
        </div>
      </div>

      <div className="metrics-grid">
        <div className="metric">
          <label>Risk Score</label>
          <div className="risk-bar">
            <div className="risk-fill" style={{ width: `${data.risk_score}%` }}></div>
          </div>
          <p>{data.risk_score.toFixed(1)}/100</p>
        </div>

        <div className="metric">
          <label>Entries Parsed</label>
          <p className="metric-value">{data.entries_parsed}</p>
        </div>

        <div className="metric">
          <label>Threats Found</label>
          <p className="metric-value highlight">{data.threats_found}</p>
        </div>

        <div className="metric">
          <label>Log Type</label>
          <p className="metric-value">{data.log_type}</p>
        </div>
      </div>

      {data.results && (
        <div className="threats-section">
          <h3>Detected Threats</h3>

          {Object.keys(data.results.failed_logins).length > 0 && (
            <div className="threat-item danger">
              <h4>🔴 Failed Login Attempts</h4>
              <div className="threat-list">
                {Object.entries(data.results.failed_logins).map(([user, count]) => (
                  <div key={user} className="threat-entry">
                    <span>{user}</span>
                    <span className="badge">{count}</span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {Object.keys(data.results.http_404_errors).length > 0 && (
            <div className="threat-item warning">
              <h4>⚠️ HTTP 404 Errors</h4>
              <div className="threat-list">
                {Object.entries(data.results.http_404_errors).map(([ip, count]) => (
                  <div key={ip} className="threat-entry">
                    <span>{ip}</span>
                    <span className="badge">{count}</span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {Object.keys(data.results.suspicious_user_agents).length > 0 && (
            <div className="threat-item warning">
              <h4>🤖 Suspicious User Agents</h4>
              <div className="threat-list">
                {Object.entries(data.results.suspicious_user_agents).map(([agent, count]) => (
                  <div key={agent} className="threat-entry">
                    <span className="agent-name">{agent}</span>
                    <span className="badge">{count}</span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {Object.keys(data.results.high_frequency_ips).length > 0 && (
            <div className="threat-item critical">
              <h4>🚨 High Frequency IPs</h4>
              <div className="threat-list">
                {Object.entries(data.results.high_frequency_ips).map(([ip, count]) => (
                  <div key={ip} className="threat-entry">
                    <span>{ip}</span>
                    <span className="badge">{count} req</span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  )
}

export default ResultsCard
