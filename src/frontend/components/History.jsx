import React from 'react'
import './History.css'

function History({ analyses }) {
  return (
    <div className="history-view">
      <h1>📜 Analysis History</h1>
      
      {analyses.length === 0 ? (
        <div className="empty-state">
          <p>No analysis history yet</p>
        </div>
      ) : (
        <div className="history-table">
          <div className="table-header">
            <div>Filename</div>
            <div>Type</div>
            <div>Risk</div>
            <div>Threats</div>
            <div>Entries</div>
            <div>Date</div>
          </div>
          {analyses.map((analysis) => (
            <div key={analysis.id} className="table-row">
              <div>{analysis.filename}</div>
              <div><span className="type-badge">{analysis.log_type}</span></div>
              <div>{analysis.risk_score.toFixed(1)}</div>
              <div>{analysis.threats_found}</div>
              <div>{analysis.entries_parsed}</div>
              <div className="date">{new Date(analysis.timestamp).toLocaleDateString()}</div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

export default History
