#!/usr/bin/env python3
"""
Simple HTTP server for ShadowScan dashboard
"""
import http.server
import socketserver
import os

PORT = 8000
Handler = http.server.SimpleHTTPRequestHandler

os.chdir('/Users/user/Documents/Python Log Analysis')

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"""
╔═══════════════════════════════════════════════════════════╗
║          🌐 ShadowScan Dashboard Server                  ║
╚═══════════════════════════════════════════════════════════╝

✓ Dashboard running at: http://localhost:8000/dashboard.html
✓ Backend API at:       http://localhost:5000/api

Features:
  ✓ Real-time threat detection
  ✓ AI-powered insights
  ✓ Risk scoring & analysis
  ✓ Beautiful modern UI

Press Ctrl+C to stop.
""")
    httpd.serve_forever()
