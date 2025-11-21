"""
ShadowScan Full-Stack Application
Advanced Log Analysis & Threat Detection Backend API
"""

import os
import json
import sqlite3
from datetime import datetime
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.log_parser import LogParser
from src.log_analyzer import LogAnalyzer
from src.report_generator import ReportGenerator

app = Flask(__name__)

# Enable CORS for all routes
CORS(app, resources={
    r"/api/*": {
        "origins": ["*", "null"],
        "methods": ["GET", "POST", "OPTIONS"],
        "allow_headers": ["Content-Type"]
    }
})

app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max

# Directories
os.makedirs('uploads', exist_ok=True)
os.makedirs('output', exist_ok=True)
os.makedirs('database', exist_ok=True)

# Database setup
DB_PATH = 'database/shadowscan.db'

def init_db():
    """Initialize database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY,
            filename TEXT,
            log_type TEXT,
            entries_parsed INTEGER,
            threats_found INTEGER,
            risk_score REAL,
            timestamp DATETIME,
            data JSON
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY,
            analysis_id INTEGER,
            threat_type TEXT,
            severity TEXT,
            description TEXT,
            timestamp DATETIME,
            FOREIGN KEY(analysis_id) REFERENCES analyses(id)
        )
    ''')
    
    conn.commit()
    conn.close()

init_db()

def calculate_risk_score(results):
    """Calculate overall risk score (0-100)."""
    score = 0
    
    # Failed logins (max 30 points)
    if results.failed_logins:
        failed_count = sum(results.failed_logins.values())
        score += min(30, failed_count * 0.5)
    
    # 404 errors (max 20 points)
    if results.http_404_errors:
        error_count = sum(results.http_404_errors.values())
        score += min(20, error_count * 0.3)
    
    # Suspicious agents (max 25 points)
    if results.suspicious_user_agents:
        agent_count = sum(results.suspicious_user_agents.values())
        score += min(25, agent_count * 0.4)
    
    # High frequency IPs (max 25 points)
    if results.high_frequency_ips:
        ip_count = sum(results.high_frequency_ips.values())
        score += min(25, ip_count * 2)
    
    return round(score, 2)

def get_severity_level(risk_score):
    """Get severity level based on risk score."""
    if risk_score >= 75:
        return "CRITICAL"
    elif risk_score >= 50:
        return "HIGH"
    elif risk_score >= 25:
        return "MEDIUM"
    else:
        return "LOW"

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'ShadowScan API Running',
        'version': '2.0.0',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/analyze', methods=['POST'])
def analyze_log():
    """Analyze uploaded log file."""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Save file
        filepath = os.path.join('uploads', file.filename)
        file.save(filepath)
        
        # Parse and analyze
        parser = LogParser()
        analyzer = LogAnalyzer()
        generator = ReportGenerator()
        
        log_type = parser.detect_log_type(filepath)
        
        if log_type == 'AUTH':
            entries = parser.parse_auth_log(filepath)
            results = analyzer.analyze_auth_logs(entries)
        elif log_type == 'NGINX':
            entries = parser.parse_nginx_log(filepath)
            results = analyzer.analyze_nginx_logs(entries)
        else:
            return jsonify({'error': 'Unknown log format'}), 400
        
        # Calculate metrics
        risk_score = calculate_risk_score(results)
        severity = get_severity_level(risk_score)
        threat_count = (
            len(results.failed_logins) +
            len(results.http_404_errors) +
            len(results.suspicious_user_agents) +
            len(results.high_frequency_ips)
        )
        
        # Save to database
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        analysis_data = {
            'failed_logins': results.failed_logins,
            'http_404_errors': results.http_404_errors,
            'suspicious_user_agents': results.suspicious_user_agents,
            'high_frequency_ips': results.high_frequency_ips
        }
        
        cursor.execute('''
            INSERT INTO analyses (filename, log_type, entries_parsed, threats_found, risk_score, timestamp, data)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (file.filename, log_type, len(entries), threat_count, risk_score, datetime.now().isoformat(), json.dumps(analysis_data)))
        
        analysis_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'analysis_id': analysis_id,
            'log_type': log_type,
            'entries_parsed': len(entries),
            'risk_score': risk_score,
            'severity': severity,
            'threats_found': threat_count,
            'results': {
                'failed_logins': results.failed_logins,
                'http_404_errors': results.http_404_errors,
                'suspicious_user_agents': results.suspicious_user_agents,
                'high_frequency_ips': results.high_frequency_ips,
                'total_suspicious_requests': results.total_suspicious_requests
            }
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/sample-analysis/<log_type>', methods=['GET'])
def sample_analysis(log_type):
    """Analyze sample logs."""
    try:
        parser = LogParser()
        analyzer = LogAnalyzer()
        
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
        
        risk_score = calculate_risk_score(results)
        severity = get_severity_level(risk_score)
        threat_count = (
            len(results.failed_logins) +
            len(results.http_404_errors) +
            len(results.suspicious_user_agents) +
            len(results.high_frequency_ips)
        )
        
        return jsonify({
            'success': True,
            'log_type': log_type.upper(),
            'entries_parsed': len(entries),
            'risk_score': risk_score,
            'severity': severity,
            'threats_found': threat_count,
            'results': {
                'failed_logins': results.failed_logins,
                'http_404_errors': results.http_404_errors,
                'suspicious_user_agents': results.suspicious_user_agents,
                'high_frequency_ips': results.high_frequency_ips,
                'total_suspicious_requests': results.total_suspicious_requests
            }
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    """Get analysis history."""
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM analyses ORDER BY timestamp DESC LIMIT 50')
        rows = cursor.fetchall()
        conn.close()
        
        analyses = []
        for row in rows:
            analyses.append({
                'id': row['id'],
                'filename': row['filename'],
                'log_type': row['log_type'],
                'entries_parsed': row['entries_parsed'],
                'threats_found': row['threats_found'],
                'risk_score': row['risk_score'],
                'timestamp': row['timestamp']
            })
        
        return jsonify({'success': True, 'analyses': analyses})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/analysis/<int:analysis_id>', methods=['GET'])
def get_analysis(analysis_id):
    """Get detailed analysis."""
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM analyses WHERE id = ?', (analysis_id,))
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            return jsonify({'error': 'Analysis not found'}), 404
        
        return jsonify({
            'success': True,
            'analysis': {
                'id': row['id'],
                'filename': row['filename'],
                'log_type': row['log_type'],
                'entries_parsed': row['entries_parsed'],
                'threats_found': row['threats_found'],
                'risk_score': row['risk_score'],
                'timestamp': row['timestamp'],
                'data': json.loads(row['data'])
            }
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get overall statistics."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) as total_analyses FROM analyses')
        total = cursor.fetchone()[0]
        
        cursor.execute('SELECT AVG(risk_score) as avg_score FROM analyses')
        avg_score = cursor.fetchone()[0] or 0
        
        cursor.execute('SELECT SUM(threats_found) as total_threats FROM analyses')
        total_threats = cursor.fetchone()[0] or 0
        
        conn.close()
        
        return jsonify({
            'success': True,
            'stats': {
                'total_analyses': total,
                'average_risk_score': round(avg_score, 2),
                'total_threats_detected': total_threats
            }
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("""
╔═══════════════════════════════════════════════════════════╗
║           🔍 ShadowScan Full-Stack API v2.0              ║
╚═══════════════════════════════════════════════════════════╝

🚀 Backend API running on http://localhost:5000
📍 Frontend will connect from http://localhost:5173

📊 Features:
  ✓ Advanced threat analysis
  ✓ SQLite database storage
  ✓ Risk scoring system
  ✓ Analysis history tracking
  ✓ Real-time threat detection

Press Ctrl+C to stop.
""")
    app.run(debug=True, host='localhost', port=5000, threaded=True)
