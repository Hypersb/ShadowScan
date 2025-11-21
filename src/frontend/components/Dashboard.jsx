import React, { useState } from 'react'
import axios from 'axios'
import { AlertCircle, TrendingUp, Shield, Zap } from 'lucide-react'
import FileUpload from './FileUpload'
import ResultsCard from './ResultsCard'
import StatsOverview from './StatsOverview'
import './Dashboard.css'

function Dashboard({ onAnalysisComplete, stats }) {
  const [analysis, setAnalysis] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const handleAnalysisComplete = (result) => {
    setAnalysis(result)
    onAnalysisComplete({
      id: result.analysis_id,
      filename: result.filename || 'Sample Analysis',
      log_type: result.log_type,
      entries_parsed: result.entries_parsed,
      threats_found: result.threats_found,
      risk_score: result.risk_score,
      timestamp: new Date().toISOString()
    })
  }

  const runSampleAnalysis = async (sampleType) => {
    setLoading(true)
    setError(null)
    try {
      const response = await axios.get(`/api/sample-analysis/${sampleType}`)
      handleAnalysisComplete({
        ...response.data,
        filename: `${sampleType}.log`
      })
    } catch (err) {
      setError(err.response?.data?.error || 'Analysis failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h1>🔍 ShadowScan Dashboard</h1>
        <p>Real-time Log Analysis & Threat Detection</p>
      </div>

      {stats && <StatsOverview stats={stats} />}

      <div className="dashboard-content">
        <div className="upload-section">
          <FileUpload onAnalysisComplete={handleAnalysisComplete} setError={setError} />

          <div className="sample-section">
            <h3>📊 Quick Test with Samples</h3>
            <div className="sample-buttons">
              <button 
                className="btn btn-secondary"
                onClick={() => runSampleAnalysis('auth')}
                disabled={loading}
              >
                {loading ? '⏳ Analyzing...' : '🔐 Auth Log'}
              </button>
              <button 
                className="btn btn-secondary"
                onClick={() => runSampleAnalysis('nginx')}
                disabled={loading}
              >
                {loading ? '⏳ Analyzing...' : '🌐 Nginx Log'}
              </button>
            </div>
          </div>
        </div>

        {error && (
          <div className="error-banner">
            <AlertCircle size={20} />
            <p>{error}</p>
          </div>
        )}

        {analysis && <ResultsCard data={analysis} />}
      </div>
    </div>
  )
}

export default Dashboard
