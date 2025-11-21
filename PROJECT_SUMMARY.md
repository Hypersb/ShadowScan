# ShadowScan - Project Summary

## ✅ Project Complete

A comprehensive, production-ready log analysis tool with full detection capabilities for suspicious activity.

---

## 📋 Project Contents

### Core Application Files
- **`analyze_logs.py`** (5.3 KB) - Main CLI entry point with argument parsing
  - Automatic log type detection
  - Orchestrates parsing, analysis, and reporting
  - Professional colored output
  - Supports custom output directories

### Modular Architecture (src/)
- **`log_parser.py`** (5.8 KB) - Log format detection and parsing
  - Regex-based parsing for auth.log and nginx access logs
  - Automatic log type detection
  - Support for multiple authentication methods
  - Dataclass-based entry representation

- **`log_analyzer.py`** (7.2 KB) - Threat detection engine
  - Failed login attempt detection
  - HTTP 404 error tracking
  - High-frequency IP identification (DoS/DDoS potential)
  - Suspicious user agent detection
  - Configurable detection thresholds

- **`report_generator.py`** (13.3 KB) - Professional report generation
  - ANSI color-coded terminal output
  - JSON export with detailed findings
  - CSV export for spreadsheet analysis
  - Risk level calculation (CRITICAL/HIGH/MEDIUM/LOW)

### Documentation
- **`README.md`** (12 KB) - Complete documentation
  - Feature overview
  - Installation instructions
  - Usage examples
  - Regex pattern explanations
  - Troubleshooting guide
  - Performance metrics

- **`QUICKREF.md`** (6.7 KB) - Quick reference guide
  - Common commands
  - Detection examples
  - Use case scenarios
  - Integration tips
  - Performance optimization

- **`EXAMPLES.py`** (13 KB) - Real-world usage examples
  - Brute force detection
  - Web scanner identification
  - Daily automated monitoring
  - SIEM integration
  - Report generation
  - Custom modifications

### Testing & Samples
- **`test_tool.py`** (7.8 KB) - Comprehensive test suite
  - Log parsing tests
  - Log type detection tests
  - Suspicious activity detection tests
  - Sample file analysis tests
  - All tests pass ✓

- **`logs/auth.log`** (3.4 KB) - Sample authentication log
  - 31 log entries with failed/successful logins
  - Multiple usernames (admin, test, oracle, etc.)
  - Multiple source IPs
  - Realistic patterns

- **`logs/nginx_access.log`** (4.8 KB) - Sample nginx access log
  - 43 log entries with various request types
  - 200 OK, 404, and other status codes
  - Suspicious user agents (sqlmap, nikto, curl, etc.)
  - Normal and malicious requests mixed

### Configuration & Project Files
- **`requirements.txt`** - Dependencies (Python stdlib only)
- **`.gitignore`** - Git ignore patterns
- **`src/__init__.py`** - Package initialization

### Generated Output (Examples)
- **`output/suspicious_activity.json`** - Detailed JSON report
- **`output/flagged_ips.csv`** - CSV flagged IPs list

---

## 🎯 Key Features Implemented

### ✓ Detection Capabilities
- [x] Failed login attempt tracking
- [x] HTTP 404 error detection
- [x] High request frequency IPs (100+ requests)
- [x] Suspicious user agent identification
- [x] Automatic log format detection
- [x] Multi-source IP correlation

### ✓ Report Formats
- [x] Colored terminal summary with threat levels
- [x] JSON export with complete details
- [x] CSV export with risk ratings
- [x] Professional formatting
- [x] Configurable output locations

### ✓ Code Quality
- [x] Clean modular architecture
- [x] Comprehensive inline comments
- [x] Regex-based log parsing
- [x] Dictionary-based aggregation
- [x] Dataclass for type safety
- [x] Error handling

### ✓ Documentation
- [x] Full README with examples
- [x] Quick reference guide
- [x] 12 real-world usage examples
- [x] Troubleshooting guide
- [x] Module documentation
- [x] Regex pattern explanations

---

## 📊 Statistics

| Metric | Count |
|--------|-------|
| Total Files | 14 |
| Total Lines of Code | ~1,200 |
| Core Modules | 3 |
| Detection Types | 4 |
| Report Formats | 3 |
| Sample Log Entries | 74 |
| Documentation Pages | 3 |
| Example Scenarios | 12 |
| Test Cases | 5 |

---

## 🚀 Quick Start

### Installation (No external dependencies!)
```bash
cd "ShadowScan"
```

### Run Tests
```bash
python3 test_tool.py
```

### Analyze Sample Logs
```bash
# Auth log analysis
python3 analyze_logs.py logs/auth.log

# Nginx log analysis
python3 analyze_logs.py logs/nginx_access.log

# Custom output directory
python3 analyze_logs.py logs/auth.log --output-dir ./reports
```

### Analyze Real System Logs
```bash
python3 analyze_logs.py /var/log/auth.log --output-dir ./security_analysis
```

---

## 🔍 Detection Examples

### Failed Login Pattern
```
Input: "Nov 21 10:15:23 server sshd[2341]: Failed password for invalid user admin from 192.168.1.100"
Output: admin from 192.168.1.100 - FAILED LOGIN DETECTED
```

### HTTP 404 Detection
```
Input: "192.168.1.200 - - [21/Nov/2025:10:02:00 +0000] "GET /admin.php HTTP/1.1" 404 512 "-" "sqlmap/1.8.2""
Output: 192.168.1.200 requesting /admin.php - SUSPICIOUS (sqlmap detected)
```

### High Frequency Detection
```
Input: 192.168.1.230 with 250 requests
Output: HIGH REQUEST FREQUENCY - Potential DoS/scanning activity
```

---

## 📈 Output Examples

### Terminal Report
```
================================================================================
  LOG ANALYSIS REPORT - Suspicious Activity Detection
================================================================================

[!] FAILED LOGIN ATTEMPTS
────────────────────────────────────────────────────────────────────────────────

Total unique users with failed logins: 6
Total failed login attempts: 26

  ● admin: 7 attempts
  ● test: 5 attempts
  ● oracle: 5 attempts

[!] SUSPICIOUS USER AGENTS
────────────────────────────────────────────────────────────────────────────────

Total unique suspicious user agents: 6
Total requests with suspicious agents: 28

  ● sqlmap/1.8.2: 5 requests
  ● nikto/2.1.6: 5 requests
  ● curl/7.64.1: 5 requests
```

### JSON Report
```json
{
  "timestamp": "2025-11-21T13:19:15.968973",
  "summary": {
    "failed_logins_count": 6,
    "failed_logins_total": 26,
    "http_404_ips_count": 3,
    "suspicious_user_agents_count": 6
  },
  "failed_login_attempts": {
    "by_username": {...},
    "details": [...]
  }
}
```

### CSV Report
```
IP Address,Failed Logins,404 Errors,High Frequency Requests,Threat Types,Risk Level
192.168.1.100,15,0,0,FAILED_LOGIN,MEDIUM
192.168.1.200,0,5,0,HTTP_404,LOW
192.168.1.201,0,4,0,HTTP_404,LOW
```

---

## 🛠️ Architecture

```
analyze_logs.py (CLI entry point)
        ↓
LogParser (src/log_parser.py)
    ├─ parse_auth_log()
    ├─ parse_nginx_log()
    └─ detect_log_type()
        ↓
LogAnalyzer (src/log_analyzer.py)
    ├─ analyze_auth_logs()
    ├─ analyze_nginx_logs()
    └─ combine_results()
        ↓
ReportGenerator (src/report_generator.py)
    ├─ generate_terminal_report()
    ├─ export_to_json()
    └─ export_to_csv()
        ↓
Output:
    ├─ Terminal (colored)
    ├─ JSON file
    └─ CSV file
```

---

## 🔐 Security Considerations

- **IP Blocking**: Use CSV export to generate firewall rules
- **Threshold Tuning**: Modify thresholds in log_analyzer.py for your environment
- **Daily Monitoring**: Set up cron jobs for regular analysis
- **SIEM Integration**: Export JSON to Splunk, ELK, etc.
- **False Positives**: Review and whitelist legitimate tools

---

## 💡 Real-World Use Cases

1. **Brute Force Detection** - Identify and block SSH attack sources
2. **Web Scanner Identification** - Detect reconnaissance activities
3. **DoS/DDoS Detection** - Find sources of high-frequency requests
4. **Daily Security Audits** - Automated log analysis
5. **Incident Response** - Correlate threats across log sources
6. **Compliance Reporting** - Generate audit trail reports
7. **Threat Intelligence** - Build IP reputation lists

---

## 📝 Development Notes

### Regex Patterns Used
- **Auth Log**: Captures timestamp, hostname, process, message, username, IP
- **Nginx Log**: Captures IP, timestamp, method, path, status code, user agent
- **Failed Login**: Specific pattern matching for authentication failures
- **Successful Login**: Pattern matching for successful authentication

### Data Structures
- **AuthLogEntry**: Dataclass for structured auth log data
- **NginxLogEntry**: Dataclass for structured nginx log data
- **AnalysisResult**: Dataclass containing all analysis findings
- **Dictionary-based Counting**: Efficient frequency aggregation

### Algorithm Complexity
- **Parsing**: O(n) - linear scan through log lines
- **Analysis**: O(n) - single pass with hash table lookups
- **Reporting**: O(m log m) - sorting for top results display
- **Space**: O(k) - where k = unique IPs/users

---

## 🎓 Learning Value

This project demonstrates:
- ✓ Modular Python design
- ✓ Regular expression patterns
- ✓ Data aggregation with dictionaries
- ✓ ANSI color terminal output
- ✓ JSON/CSV file generation
- ✓ Error handling and validation
- ✓ Command-line argument parsing
- ✓ Professional documentation
- ✓ Real-world security operations
- ✓ Test-driven development

---

## 🚀 Future Enhancement Ideas

- Support for more log formats (Apache, IIS, Cloudflare)
- Machine learning-based anomaly detection
- Database backend for long-term analysis
- Email alerting for critical threats
- Integration with threat intelligence APIs
- Web UI dashboard
- Real-time streaming analysis
- Distributed log processing

---

## 📦 Deliverables Checklist

- [x] Clean modular functions
- [x] Comprehensive inline comments
- [x] Regex-based log parsing
- [x] Dictionary-based counting
- [x] Sample logs for testing
- [x] Professional colored output
- [x] JSON export
- [x] CSV export
- [x] Terminal summary report
- [x] Full documentation
- [x] Quick reference guide
- [x] Usage examples
- [x] Test suite
- [x] Error handling
- [x] Full stack project structure

---

## 📞 Support Resources

- **README.md** - Complete documentation and examples
- **QUICKREF.md** - Quick reference for common tasks
- **EXAMPLES.py** - 12 real-world usage scenarios
- **test_tool.py** - Verify installation and functionality
- **Sample logs** - Test files for validation

---

## 📄 License & Notes

Created as a comprehensive log analysis tool for security operations and incident response.

**Version**: 1.0.0  
**Python**: 3.7+  
**Dependencies**: None (Python standard library only)  
**Created**: November 21, 2025  

---

**Project Status**: ✅ COMPLETE AND FULLY FUNCTIONAL

All features implemented, tested, and documented. Ready for production use!
