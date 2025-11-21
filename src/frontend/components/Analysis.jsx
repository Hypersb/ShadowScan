import React from 'react'
import './Analysis.css'

function Analysis({ analyses }) {
  return (
    <div className="analysis-view">
      <h1>🔬 Detailed Analysis</h1>
      <p className="subtitle">Select an analysis to view detailed threat information</p>
      
      {analyses.length === 0 ? (
        <div className="empty-state">
          <p>No analyses yet. Upload a log file to get started!</p>
        </div>
      ) : (
        <div className="analyses-list">
          {analyses.map((analysis) => (
            <div key={analysis.id} className="analysis-item">
              <div className="analysis-header">
                <h3>{analysis.filename}</h3>
                <span className="badge">{analysis.log_type}</span>
              </div>
              <div className="analysis-details">
                <div className="detail">
                  <label>Risk Score</label>
                  <p>{analysis.risk_score.toFixed(1)}/100</p>
                </div>
                <div className="detail">
                  <label>Threats</label>
                  <p>{analysis.threats_found}</p>
                </div>
                <div className="detail">
                  <label>Entries</label>
                  <p>{analysis.entries_parsed}</p>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

export default Analysis
