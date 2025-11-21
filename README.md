# ShadowScan

**Production-ready cybersecurity log analysis tool for detecting SSH, web server, and suspicious activity threats**

## Overview

ShadowScan is a powerful Python-based security analysis tool that automatically detects and reports malicious activity patterns in system and web server logs. With zero external dependencies and both CLI and web interfaces, it's perfect for DevOps engineers, security analysts, and system administrators.

## Key Features

✅ **Threat Detection**
- Failed SSH login attempts with frequency analysis
- HTTP 404 errors indicating reconnaissance scanning
- Suspicious user agents (sqlmap, nikto, curl, etc.)
- High-frequency request detection for DDoS patterns

✅ **Multiple Output Formats**
- Color-coded terminal reports for quick visual analysis
- JSON export for SIEM system integration
- CSV export for spreadsheet analysis

✅ **Dual Interfaces**
- **CLI Tool**: Fast command-line analysis with instant results
- **Web Dashboard**: Modern browser interface with real-time analytics

✅ **Production-Ready**
- No external dependencies (stdlib only)
- Comprehensive error handling
- Accurate threat classification
- Ready for automated deployment

## Quick Start

### CLI Usage
```bash
# Analyze auth.log
python analyze_logs.py logs/auth.log

# Analyze nginx logs
python analyze_logs.py logs/nginx_access.log

# Custom output directory
python analyze_logs.py logs/auth.log --output-dir /custom/path
```

### Web Dashboard
```bash
# Start HTTP server
python -m http.server 8000

# Open in browser
http://localhost:8000/simple_dashboard.html
```

## What It Detects

| Threat Type | Detection Method | Output |
|-------------|-----------------|--------|
| **Failed Logins** | SSH authentication failures | List of compromised accounts |
| **404 Scanning** | HTTP reconnaissance | Suspicious IP addresses |
| **Malicious Agents** | Known attack tool signatures | Attack tool identification |
| **DDoS Patterns** | High-frequency requests | Attack source tracking |

## File Structure

```
shadowscan/
├── analyze_logs.py          # Main CLI entry point
├── simple_dashboard.html    # Web interface
├── src/
│   ├── log_parser.py       # Log parsing engine
│   ├── log_analyzer.py     # Threat detection
│   └── report_generator.py # Multi-format reporting
├── logs/
│   ├── auth.log            # Sample SSH logs
│   └── nginx_access.log    # Sample web logs
└── output/                 # Analysis reports (auto-created)
```

## Technology Stack

- **Language**: Python 3.14+
- **Dependencies**: None (stdlib only)
- **Frontend**: HTML5 + Vanilla JavaScript
- **Server**: Python built-in http.server
- **Data Formats**: JSON, CSV, Terminal output

## Sample Output

```
═══════════════════════════════════════════════════════
                   THREAT ANALYSIS REPORT
═══════════════════════════════════════════════════════

📊 FAILED LOGIN ATTEMPTS (26 total)
  admin        ████████ 7 attempts
  test         █████ 5 attempts
  oracle       █████ 5 attempts
  mysql        ████ 4 attempts
  postgres     ███ 3 attempts
  root         ██ 2 attempts

🌐 HTTP 404 ERRORS (13 total)
  192.168.1.200 █████ 5 errors
  192.168.1.201 ████ 4 errors
  192.168.1.202 ████ 4 errors

⚠️ SUSPICIOUS USER AGENTS (6 types, 28 requests)
  sqlmap       ████████ 8 requests
  nikto        ███████ 7 requests
  curl         ███████ 7 requests
  python-requests ████ 4 requests
  wget         ███ 2 requests
  Java/1.8.0   ██ 2 requests
```

## Installation

1. Clone the repository
```bash
git clone https://github.com/Hypersb/shadowscan.git
cd shadowscan
```

2. Create virtual environment (optional but recommended)
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Run analysis
```bash
python analyze_logs.py logs/auth.log
```

## Use Cases

- 🔒 **Security Monitoring** - Continuous threat detection for production systems
- 📊 **Incident Response** - Quick analysis during security events
- 🤖 **Automated Auditing** - Daily cron job reports
- 📈 **SIEM Integration** - Feed JSON data to enterprise security systems
- 🎓 **Security Training** - Learn log analysis fundamentals

## Deployment Options

- **Standalone CLI**: Run directly on servers
- **Web Dashboard**: Deploy on security workstation
- **Automated**: Configure with cron for daily analysis
- **SIEM Integration**: Export JSON to enterprise systems

## Status

✅ **v1.0.0 - Production Ready**
- 52 files committed
- All components tested and verified
- Ready for immediate deployment

## License

MIT License - Feel free to use and modify

## Author

Created by Hypersb
