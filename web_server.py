"""
ShadowScan Web Server
A Flask-based web interface for the ShadowScan log analysis tool.
"""

import os
import json
from flask import Flask, request, jsonify, send_file
from pathlib import Path
import sys

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.log_parser import LogParser
from src.log_analyzer import LogAnalyzer
from src.report_generator import ReportGenerator

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('output', exist_ok=True)

# HTML content
HTML_CONTENT = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ShadowScan - Log Analysis Dashboard</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
        }

        header {
            text-align: center;
            color: white;
            margin-bottom: 40px;
            animation: slideDown 0.6s ease-out;
        }

        header h1 {
            font-size: 3em;
            margin-bottom: 10px;
            text-shadow: 0 2px 10px rgba(0,0,0,0.3);
        }

        header p {
            font-size: 1.1em;
            opacity: 0.95;
        }

        @keyframes slideDown {
            from {
                opacity: 0;
                transform: translateY(-20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .dashboard {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-bottom: 30px;
        }

        .card {
            background: white;
            border-radius: 12px;
            padding: 30px;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1);
            animation: fadeIn 0.6s ease-out;
        }

        @keyframes fadeIn {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .card h2 {
            color: #667eea;
            margin-bottom: 20px;
            font-size: 1.5em;
        }

        .upload-area {
            border: 3px dashed #667eea;
            border-radius: 8px;
            padding: 40px;
            text-align: center;
            cursor: pointer;
            transition: all 0.3s ease;
            margin-bottom: 20px;
        }

        .upload-area:hover {
            background: #f0f4ff;
            border-color: #764ba2;
        }

        .upload-area.dragover {
            background: #e8ecff;
            border-color: #764ba2;
        }

        .upload-area input[type="file"] {
            display: none;
        }

        .upload-icon {
            font-size: 3em;
            margin-bottom: 10px;
        }

        .upload-text {
            color: #333;
            font-size: 1.1em;
        }

        .sample-buttons {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
        }

        .btn {
            flex: 1;
            padding: 12px 24px;
            border: none;
            border-radius: 6px;
            font-size: 1em;
            cursor: pointer;
            transition: all 0.3s ease;
            font-weight: 600;
            text-transform: uppercase;
        }

        .btn-primary {
            background: #667eea;
            color: white;
        }

        .btn-primary:hover {
            background: #5568d3;
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
        }

        .btn-secondary {
            background: #f59e0b;
            color: white;
        }

        .btn-secondary:hover {
            background: #d97706;
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(245, 158, 11, 0.4);
        }

        .btn-success {
            background: #10b981;
            color: white;
        }

        .btn-success:hover {
            background: #059669;
            transform: translateY(-2px);
        }

        .btn:disabled {
            opacity: 0.5;
            cursor: not-allowed;
        }

        .results-section {
            grid-column: 1 / -1;
        }

        .result-item {
            background: #f9fafb;
            border-left: 4px solid #667eea;
            padding: 15px;
            margin-bottom: 15px;
            border-radius: 4px;
        }

        .result-item.warning {
            border-left-color: #f59e0b;
        }

        .result-item.danger {
            border-left-color: #ef4444;
        }

        .result-item.success {
            border-left-color: #10b981;
        }

        .result-title {
            font-weight: 600;
            color: #333;
            margin-bottom: 8px;
        }

        .result-value {
            color: #667eea;
            font-size: 1.3em;
            font-weight: bold;
        }

        .details {
            margin-top: 10px;
            color: #666;
            font-size: 0.9em;
            padding-top: 10px;
            border-top: 1px solid #e5e7eb;
        }

        .loading {
            display: none;
            text-align: center;
            padding: 20px;
        }

        .spinner {
            border: 4px solid #f3f3f3;
            border-top: 4px solid #667eea;
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 1s linear infinite;
            margin: 0 auto 15px;
        }

        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        .error {
            background: #fee2e2;
            border: 1px solid #fecaca;
            color: #991b1b;
            padding: 15px;
            border-radius: 6px;
            margin-bottom: 15px;
            display: none;
        }

        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-bottom: 20px;
        }

        .stat-box {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
        }

        .stat-number {
            font-size: 2em;
            font-weight: bold;
            margin-bottom: 5px;
        }

        .stat-label {
            font-size: 0.9em;
            opacity: 0.9;
        }

        .threat-list {
            list-style: none;
        }

        .threat-list li {
            padding: 10px;
            border-bottom: 1px solid #e5e7eb;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .threat-list li:last-child {
            border-bottom: none;
        }

        .threat-badge {
            background: #667eea;
            color: white;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.8em;
            font-weight: 600;
        }

        .threat-badge.high {
            background: #ef4444;
        }

        .threat-badge.medium {
            background: #f59e0b;
        }

        .footer {
            text-align: center;
            color: white;
            margin-top: 40px;
            opacity: 0.8;
        }

        @media (max-width: 768px) {
            .dashboard {
                grid-template-columns: 1fr;
            }

            header h1 {
                font-size: 2em;
            }

            .sample-buttons {
                flex-direction: column;
            }
        }

        .download-buttons {
            display: flex;
            gap: 10px;
            margin-top: 15px;
        }

        .btn-download {
            flex: 1;
            padding: 10px 20px;
            background: #10b981;
            color: white;
            border: none;
            border-radius: 6px;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.3s ease;
        }

        .btn-download:hover {
            background: #059669;
        }

        .file-name {
            color: #667eea;
            font-weight: 600;
            margin-top: 10px;
        }

        .empty-state {
            text-align: center;
            padding: 40px;
            color: #999;
        }

        .empty-state-icon {
            font-size: 3em;
            margin-bottom: 10px;
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🔍 ShadowScan</h1>
            <p>Real-time Log Analysis & Threat Detection Dashboard</p>
        </header>

        <div class="dashboard">
            <!-- Upload Card -->
            <div class="card">
                <h2>📤 Upload Log File</h2>
                <div class="upload-area" id="uploadArea">
                    <div class="upload-icon">📁</div>
                    <input type="file" id="fileInput" accept=".log,.txt">
                    <div class="upload-text">Drag & drop your log file here or click to select</div>
                </div>
                <div class="file-name" id="fileName"></div>
            </div>

            <!-- Sample Analysis Card -->
            <div class="card">
                <h2>📊 Sample Analysis</h2>
                <p style="color: #666; margin-bottom: 15px;">Test with sample log files:</p>
                <div class="sample-buttons">
                    <button class="btn btn-secondary" onclick="analyzeSample('auth')">
                        Auth Log
                    </button>
                    <button class="btn btn-secondary" onclick="analyzeSample('nginx')">
                        Nginx Log
                    </button>
                </div>
            </div>

            <!-- Results Card -->
            <div class="card results-section">
                <h2>📈 Analysis Results</h2>
                <div class="error" id="errorMessage"></div>
                <div class="loading" id="loading">
                    <div class="spinner"></div>
                    <p>Analyzing log file...</p>
                </div>
                <div id="resultsContainer">
                    <div class="empty-state">
                        <div class="empty-state-icon">⏳</div>
                        <p>Upload a log file or use a sample to get started</p>
                    </div>
                </div>
            </div>
        </div>

        <div class="footer">
            <p>🚀 ShadowScan v1.0.0 | Powered by Python & Flask</p>
        </div>
    </div>

    <script>
        const uploadArea = document.getElementById('uploadArea');
        const fileInput = document.getElementById('fileInput');
        const resultsContainer = document.getElementById('resultsContainer');
        const loading = document.getElementById('loading');
        const errorMessage = document.getElementById('errorMessage');
        const fileName = document.getElementById('fileName');

        // Drag and drop handlers
        uploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            uploadArea.classList.add('dragover');
        });

        uploadArea.addEventListener('dragleave', () => {
            uploadArea.classList.remove('dragover');
        });

        uploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            uploadArea.classList.remove('dragover');
            fileInput.files = e.dataTransfer.files;
            handleFileSelect();
        });

        uploadArea.addEventListener('click', () => {
            fileInput.click();
        });

        fileInput.addEventListener('change', handleFileSelect);

        function handleFileSelect() {
            const file = fileInput.files[0];
            if (!file) return;

            fileName.textContent = `Selected: ${file.name}`;
            analyzeFile(file);
        }

        function analyzeFile(file) {
            const formData = new FormData();
            formData.append('file', file);

            showLoading(true);
            errorMessage.style.display = 'none';

            fetch('/api/analyze', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                showLoading(false);
                if (data.success) {
                    displayResults(data);
                } else {
                    showError(data.error);
                }
            })
            .catch(error => {
                showLoading(false);
                showError(error.message);
            });
        }

        function analyzeSample(logType) {
            showLoading(true);
            errorMessage.style.display = 'none';

            fetch(`/api/sample-analysis/${logType}`)
            .then(response => response.json())
            .then(data => {
                showLoading(false);
                if (data.success) {
                    displayResults(data);
                } else {
                    showError(data.error);
                }
            })
            .catch(error => {
                showLoading(false);
                showError(error.message);
            });
        }

        function displayResults(data) {
            let html = `
                <div class="stats-grid">
                    <div class="stat-box">
                        <div class="stat-number">${data.entries_parsed}</div>
                        <div class="stat-label">Entries Parsed</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-number">${data.log_type}</div>
                        <div class="stat-label">Log Type</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-number">${Object.keys(data.results).filter(k => data.results[k] && Object.keys(data.results[k]).length > 0).length}</div>
                        <div class="stat-label">Threats Found</div>
                    </div>
                </div>
            `;

            // Failed Logins
            if (data.results.failed_logins && Object.keys(data.results.failed_logins).length > 0) {
                html += `
                    <div class="result-item danger">
                        <div class="result-title">🔴 Failed Login Attempts</div>
                        <div class="result-value">${Object.values(data.results.failed_logins).reduce((a, b) => a + b, 0)} attempts</div>
                        <div class="details">
                            <strong>Users affected:</strong>
                            <ul class="threat-list">
                                ${Object.entries(data.results.failed_logins).map(([user, count]) => 
                                    `<li>${user} <span class="threat-badge high">${count}</span></li>`
                                ).join('')}
                            </ul>
                        </div>
                    </div>
                `;
            }

            // 404 Errors
            if (data.results.http_404_errors && Object.keys(data.results.http_404_errors).length > 0) {
                html += `
                    <div class="result-item warning">
                        <div class="result-title">⚠️ HTTP 404 Errors</div>
                        <div class="result-value">${Object.values(data.results.http_404_errors).reduce((a, b) => a + b, 0)} errors</div>
                        <div class="details">
                            <strong>IPs with 404s:</strong>
                            <ul class="threat-list">
                                ${Object.entries(data.results.http_404_errors).map(([ip, count]) => 
                                    `<li>${ip} <span class="threat-badge medium">${count}</span></li>`
                                ).join('')}
                            </ul>
                        </div>
                    </div>
                `;
            }

            // Suspicious User Agents
            if (data.results.suspicious_user_agents && Object.keys(data.results.suspicious_user_agents).length > 0) {
                html += `
                    <div class="result-item warning">
                        <div class="result-title">🤖 Suspicious User Agents</div>
                        <div class="result-value">${Object.keys(data.results.suspicious_user_agents).length} agents</div>
                        <div class="details">
                            <strong>Detected agents:</strong>
                            <ul class="threat-list">
                                ${Object.entries(data.results.suspicious_user_agents).map(([agent, count]) => 
                                    `<li>${agent} <span class="threat-badge">${count}</span></li>`
                                ).join('')}
                            </ul>
                        </div>
                    </div>
                `;
            }

            // High Frequency IPs
            if (data.results.high_frequency_ips && Object.keys(data.results.high_frequency_ips).length > 0) {
                html += `
                    <div class="result-item danger">
                        <div class="result-title">🚨 High Frequency IPs (Potential DoS)</div>
                        <div class="result-value">${Object.keys(data.results.high_frequency_ips).length} IPs</div>
                        <div class="details">
                            <strong>Suspicious IPs:</strong>
                            <ul class="threat-list">
                                ${Object.entries(data.results.high_frequency_ips).map(([ip, count]) => 
                                    `<li>${ip} <span class="threat-badge high">${count} requests</span></li>`
                                ).join('')}
                            </ul>
                        </div>
                    </div>
                `;
            }

            // Download buttons
            html += `
                <div class="download-buttons">
                    <button class="btn-download" onclick="downloadReport('json')">📥 Download JSON</button>
                    <button class="btn-download" onclick="downloadReport('csv')">📥 Download CSV</button>
                </div>
            `;

            resultsContainer.innerHTML = html;
        }

        function showLoading(show) {
            loading.style.display = show ? 'block' : 'none';
            if (show) {
                resultsContainer.style.display = 'none';
            } else {
                resultsContainer.style.display = 'block';
            }
        }

        function showError(message) {
            errorMessage.textContent = `❌ Error: ${message}`;
            errorMessage.style.display = 'block';
        }

        function downloadReport(format) {
            const endpoint = format === 'json' ? '/api/download-json' : '/api/download-csv';
            window.location.href = endpoint;
        }
    </script>
</body>
</html>'''


@app.route('/')
def index():
    """Main dashboard page."""
    return HTML_CONTENT


@app.route('/api/analyze', methods=['POST'])
def analyze_log():
    """API endpoint to analyze uploaded log file."""
    try:
        # Check if file is provided
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Save uploaded file
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)
        
        # Parse and analyze the log file
        parser = LogParser()
        analyzer = LogAnalyzer()
        generator = ReportGenerator()
        
        # Detect log type and parse
        log_type = parser.detect_log_type(filepath)
        
        if log_type == 'AUTH':
            entries = parser.parse_auth_log(filepath)
            results = analyzer.analyze_auth_logs(entries)
        elif log_type == 'NGINX':
            entries = parser.parse_nginx_log(filepath)
            results = analyzer.analyze_nginx_logs(entries)
        else:
            return jsonify({'error': 'Unknown log file format'}), 400
        
        # Generate reports
        json_report = generator.export_to_json(results)
        
        # Parse JSON string to dict for response
        json_data = json.loads(json_report)
        
        return jsonify({
            'success': True,
            'log_type': log_type,
            'entries_parsed': len(entries),
            'results': {
                'failed_logins': results.failed_logins,
                'http_404_errors': results.http_404_errors,
                'high_frequency_ips': results.high_frequency_ips,
                'suspicious_user_agents': results.suspicious_user_agents,
                'total_suspicious_requests': results.total_suspicious_requests
            },
            'report': json_data
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/sample-analysis/<log_type>')
def sample_analysis(log_type):
    """Analyze sample log files."""
    try:
        parser = LogParser()
        analyzer = LogAnalyzer()
        generator = ReportGenerator()
        
        if log_type == 'auth':
            filepath = 'logs/auth.log'
            entries = parser.parse_auth_log(filepath)
            results = analyzer.analyze_auth_logs(entries)
        elif log_type == 'nginx':
            filepath = 'logs/nginx_access.log'
            entries = parser.parse_nginx_log(filepath)
            results = analyzer.analyze_nginx_logs(entries)
        else:
            return jsonify({'error': 'Invalid log type'}), 400
        
        # Generate reports
        json_report = generator.export_to_json(results)
        json_data = json.loads(json_report)
        
        return jsonify({
            'success': True,
            'log_type': log_type.upper(),
            'entries_parsed': len(entries),
            'results': {
                'failed_logins': results.failed_logins,
                'http_404_errors': results.http_404_errors,
                'high_frequency_ips': results.high_frequency_ips,
                'suspicious_user_agents': results.suspicious_user_agents,
                'total_suspicious_requests': results.total_suspicious_requests
            },
            'report': json_data
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/download-json')
def download_json():
    """Download last generated JSON report."""
    try:
        return send_file('output/suspicious_activity.json', as_attachment=True)
    except:
        return jsonify({'error': 'No report available'}), 404


@app.route('/api/download-csv')
def download_csv():
    """Download last generated CSV report."""
    try:
        return send_file('output/flagged_ips.csv', as_attachment=True)
    except:
        return jsonify({'error': 'No report available'}), 404


@app.route('/api/health')
def health():
    """Health check endpoint."""
    return jsonify({'status': 'ShadowScan running', 'version': '1.0.0'})


if __name__ == '__main__':
    print("""
╔════════════════════════════════════════════════════════════════════╗
║                    ShadowScan Web Server                          ║
╚════════════════════════════════════════════════════════════════════╝

🚀 Starting web server...
📍 Access at: http://localhost:5000

Features:
  ✓ Upload and analyze log files
  ✓ Test with sample logs
  ✓ Download JSON/CSV reports
  ✓ Real-time threat detection

Press Ctrl+C to stop the server.
""")
    app.run(debug=True, host='localhost', port=5000)
