import React, { useState, useEffect } from 'react'
import axios from 'axios'
import Dashboard from './components/Dashboard'
import Analysis from './components/Analysis'
import History from './components/History'
import Sidebar from './components/Sidebar'
import './App.css'

function App() {
  const [currentView, setCurrentView] = useState('dashboard')
  const [analyses, setAnalyses] = useState([])
  const [stats, setStats] = useState(null)
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    loadStats()
    loadHistory()
  }, [])

  const loadStats = async () => {
    try {
      const response = await axios.get('/api/stats')
      setStats(response.data.stats)
    } catch (error) {
      console.error('Failed to load stats:', error)
    }
  }

  const loadHistory = async () => {
    try {
      const response = await axios.get('/api/history')
      setAnalyses(response.data.analyses)
    } catch (error) {
      console.error('Failed to load history:', error)
    }
  }

  const handleNewAnalysis = (newAnalysis) => {
    setAnalyses([newAnalysis, ...analyses])
    loadStats()
  }

  return (
    <div className="app-container">
      <Sidebar currentView={currentView} setCurrentView={setCurrentView} />
      <main className="main-content">
        {currentView === 'dashboard' && (
          <Dashboard onAnalysisComplete={handleNewAnalysis} stats={stats} />
        )}
        {currentView === 'analysis' && (
          <Analysis analyses={analyses} onSelectAnalysis={() => {}} />
        )}
        {currentView === 'history' && (
          <History analyses={analyses} onReload={loadHistory} />
        )}
      </main>
    </div>
  )
}

export default App
