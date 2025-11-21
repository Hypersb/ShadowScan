import React, { useRef } from 'react'
import axios from 'axios'
import { Upload } from 'lucide-react'
import './FileUpload.css'

function FileUpload({ onAnalysisComplete, setError }) {
  const [dragging, setDragging] = React.useState(false)
  const [loading, setLoading] = React.useState(false)
  const fileInputRef = useRef(null)

  const handleDrag = (e) => {
    e.preventDefault()
    setDragging(true)
  }

  const handleDragLeave = () => {
    setDragging(false)
  }

  const handleDrop = (e) => {
    e.preventDefault()
    setDragging(false)
    const files = e.dataTransfer.files
    if (files.length > 0) {
      uploadFile(files[0])
    }
  }

  const handleFileSelect = (e) => {
    const files = e.target.files
    if (files.length > 0) {
      uploadFile(files[0])
    }
  }

  const uploadFile = async (file) => {
    if (!file.name.endsWith('.log') && !file.name.endsWith('.txt')) {
      setError('Please upload a .log or .txt file')
      return
    }

    setLoading(true)
    setError(null)

    try {
      const formData = new FormData()
      formData.append('file', file)

      const response = await axios.post('/api/analyze', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      })

      onAnalysisComplete({
        ...response.data,
        filename: file.name
      })
    } catch (err) {
      setError(err.response?.data?.error || 'Upload failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="file-upload">
      <div
        className={`upload-area ${dragging ? 'dragging' : ''}`}
        onDragOver={handleDrag}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
        onClick={() => fileInputRef.current?.click()}
      >
        <Upload size={48} className="upload-icon" />
        <h3>Drag & Drop Log File</h3>
        <p>or click to select</p>
        <input
          ref={fileInputRef}
          type="file"
          accept=".log,.txt"
          onChange={handleFileSelect}
          style={{ display: 'none' }}
        />
      </div>
      {loading && (
        <div className="loading-bar">
          <div className="loader"></div>
          <p>Analyzing...</p>
        </div>
      )}
    </div>
  )
}

export default FileUpload
