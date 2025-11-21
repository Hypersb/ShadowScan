# ShadowScan - Quick Reference Guide

## 🚀 Getting Started (5 Minutes)

### Installation
```bash
cd ~/Documents/Python\ Log\ Analysis
python3 -m venv venv
source venv/bin/activate
```

### First Analysis
```bash
python analyze_logs.py logs/auth.log
```

That's it! You should see a color-coded report with threat analysis.

---

## 📋 Command Reference

### Basic Usage
```bash
# Analyze auth.log
python analyze_logs.py logs/auth.log

# Analyze nginx log
python analyze_logs.py logs/nginx_access.log

# Custom output directory
python analyze_logs.py logs/auth.log --output-dir ~/reports

# Disable colors
python analyze_logs.py logs/auth.log --no-color

# Help
python analyze_logs.py --help
```

### System Logs (May need sudo)
```bash
# SSH logs
sudo python analyze_logs.py /var/log/auth.log

# Nginx logs
python analyze_logs.py /var/log/nginx/access.log

# Apache logs (if in common format)
python analyze_logs.py /var/log/apache2/access.log
```

### Batch Processing
```bash
# Process multiple files
for log in logs/*.log; do
    python analyze_logs.py "$log"
done

# Process with timestamps
for log in logs/*.log; do
    python analyze_logs.py "$log" --output-dir "output/$(date +%Y%m%d_%H%M%S)"
done
```

---

## 📊 Output Files

After running analysis, check the `output/` directory:

### 1. Terminal Report (Immediate)
- Color-coded severity indicators
- Summary statistics
- Recommendations
- Displays automatically

### 2. suspicious_activity.json (API Integration)
- Structured JSON format
- All threat details
- Timestamp correlation
- SIEM-compatible

### 3. flagged_ips.csv (Spreadsheet)
- IP addresses with threat counts
- Risk classification
- Easily imported to Excel/Sheets

---

## 🔍 Threat Indicators

### What to Look For

**🔴 CRITICAL (Score 50+)**
- Multiple attack types from same IP
- Sustained brute force attempts (>50 failures)
- Rapid scanning activity (>500 requests)

**🟠 HIGH (Score 30-49)**
- Active probing with scanning tools
- Frequent 404 errors (>30)
- Multiple failed login attempts (>20)

**🟡 MEDIUM (Score 15-29)**
- Suspicious user agents detected
- Single category threats
- Isolated attack attempts

**🟢 LOW (Score 0-14)**
- Normal traffic patterns
- Few or no detected threats
- Benign activities

---

## 🛡️ Response Actions

### For Each Threat Type

**Failed Login Attempts**
1. Review targeted usernames
2. Check failed login sources
3. Enable account lockout policies
4. Consider IP blocking

**HTTP 404 Errors**
1. Examine requested paths
2. Check for scanning patterns
3. Enable WAF rules
4. Monitor for escalation

**High-Frequency Requests**
1. Verify if legitimate (CDN, backups)
2. Implement rate limiting
3. Block source if malicious
4. Alert on repeat offenders

**Suspicious User Agents**
1. Identify scanning tool type
2. Block from security group
3. Alert security team
4. Increase monitoring

---

## 💾 Saving & Archiving

### Organize Results
```bash
# Create dated archive
mkdir -p "reports/$(date +%Y/%m/%d)"
cp output/* "reports/$(date +%Y/%m/%d)/"

# Compress old reports
gzip reports/2025/10/*.json
```

### Retention Policy
- Keep daily reports: 30 days
- Keep weekly summaries: 3 months
- Keep monthly reports: 1 year
- Keep critical incidents: Indefinitely

---

## 🔄 Automation (Cron Jobs)

### Daily Analysis (2 AM)
```bash
0 2 * * * cd ~/Documents/Python\ Log\ Analysis && python analyze_logs.py /var/log/auth.log --output-dir ~/reports/daily
```

### Hourly Web Server Logs
```bash
0 * * * * cd ~/Documents/Python\ Log\ Analysis && python analyze_logs.py /var/log/nginx/access.log --output-dir ~/reports/nginx/$(date +\%Y\%m\%d_\%H)
```

### Weekly Summary
```bash
0 3 * * 0 cd ~/Documents/Python\ Log\ Analysis && python analyze_logs.py /var/log/auth.log --output-dir ~/reports/weekly/$(date +\%Y_week%V)
```

---

## 🔗 Integration Examples

### Send to Slack
```bash
#!/bin/bash
python analyze_logs.py /var/log/auth.log --output-dir /tmp
cat /tmp/suspicious_activity.json | \
curl -X POST https://hooks.slack.com/services/YOUR/WEBHOOK \
  -H 'Content-Type: application/json' \
  -d @-
```

### Email Alert
```bash
python analyze_logs.py /var/log/auth.log --output-dir /tmp && \
mail -s "ShadowScan Report" admin@example.com < /tmp/suspicious_activity.json
```

### SIEM Integration
```bash
# Send JSON to Splunk
curl -k https://splunk.example.com:8088/services/collector \
  -H "Authorization: Splunk YOUR_TOKEN" \
  -d @output/suspicious_activity.json
```

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| File not found | Check path with `ls -la /path/to/log` |
| Permission denied | Use `sudo` or copy log to accessible location |
| No output | Check if output/ directory exists (create if needed) |
| Colors not showing | Use `--no-color` flag or check terminal |
| Unknown log type | Verify format (auth.log or nginx access.log) |
| No threats detected | Normal if logs are clean; verify parsing worked |

---

## 📊 Sample Output

### Terminal Report
```
================================================================================
  SHADOWSCAN REPORT - Suspicious Activity Detection
================================================================================

[!] FAILED LOGIN ATTEMPTS
────────────────────────────────────────────────────────────────────────────
Total unique users: 4
Total attempts: 26

  ● admin: 5 attempts
  ● root: 2 attempts
  ● test: 3 attempts
  ● oracle: 5 attempts

[!] HTTP 404 ERRORS
────────────────────────────────────────────────────────────────────────────
Total IPs with 404s: 3
Total 404 errors: 13

  ● 192.168.1.200: 5 errors [Suspicious User Agent: sqlmap]
  ● 192.168.1.201: 5 errors [Automated Tool: curl]
  ● 192.168.1.202: 3 errors [Web Scanner: nikto]

[!] SUSPICIOUS USER AGENTS
────────────────────────────────────────────────────────────────────────────
Total unique agents: 3
Total requests: 13

  ● sqlmap/1.8.2: 5 requests
  ● curl/7.64.1: 5 requests
  ● nikto/2.1.6: 3 requests
================================================================================
```

### CSV Sample
```
IP Address,Failed Logins,404 Errors,High Frequency Requests,Threat Types,Risk Level
192.168.1.100,8,0,0,FAILED_LOGIN,MEDIUM
192.168.1.200,0,5,0,HTTP_404,LOW
192.168.1.201,0,5,0,HTTP_404,LOW
192.168.1.202,0,3,0,HTTP_404,LOW
```

---

## 🎓 Learn More

| Document | Purpose |
|----------|---------|
| **README_PRODUCTION.md** | Features and overview |
| **SETUP_GUIDE.md** | Installation & advanced usage |
| **PRODUCTION_CHECKLIST.md** | Quality verification |
| **EXAMPLES.py** | Code examples & patterns |
| **src/\*.py** | Commented source code |

---

## 🚀 Pro Tips

### Tip 1: Create Alias
```bash
alias shadowscan='python ~/Documents/Python\ Log\ Analysis/analyze_logs.py'
shadowscan /var/log/auth.log
```

### Tip 2: Monitor in Real-Time
```bash
watch -n 3600 'python analyze_logs.py /var/log/auth.log'
```

### Tip 3: Diff Reports (Find New Threats)
```bash
diff <(jq .summary output/report1.json) <(jq .summary output/report2.json)
```

### Tip 4: Filter by Risk
```bash
python analyze_logs.py /var/log/auth.log && \
grep "CRITICAL\|HIGH" output/suspicious_activity.json
```

### Tip 5: Export to Excel
```bash
python analyze_logs.py /var/log/auth.log
# Use CSV export in Excel for easy analysis
open output/flagged_ips.csv
```

---

## 📞 Quick Support

### Check Python Version
```bash
python --version
# Should be 3.8 or higher
```

### Verify Installation
```bash
cd ~/Documents/Python\ Log\ Analysis
python -c "from src.log_parser import LogParser; print('✓ Installation OK')"
```

### Test with Sample
```bash
python analyze_logs.py logs/auth.log
# Should complete successfully
```

### View Help
```bash
python analyze_logs.py --help
```

---

## ✨ Quick Examples

### Simplest Analysis
```bash
python analyze_logs.py logs/auth.log
```

### Save to Custom Location
```bash
python analyze_logs.py logs/auth.log --output-dir ~/my_reports
```

### Analyze with Timestamps
```bash
python analyze_logs.py /var/log/auth.log --output-dir reports/$(date +%Y%m%d)
```

### Chain Multiple Analyses
```bash
python analyze_logs.py /var/log/auth.log && \
python analyze_logs.py /var/log/nginx/access.log && \
echo "✓ Analysis complete!"
```

---

## 🎯 Checklist for First Run

- [ ] Navigate to ShadowScan directory
- [ ] Activate virtual environment
- [ ] Run: `python analyze_logs.py logs/auth.log`
- [ ] Review terminal report
- [ ] Check `output/suspicious_activity.json`
- [ ] Check `output/flagged_ips.csv`
- [ ] Read recommendations in report
- [ ] Plan response actions
- [ ] Set up automation (cron job)
- [ ] Configure alerting (Slack/email)

---

## 🏆 You're Ready!

You now have a production-grade security analysis tool. Start with:

```bash
python analyze_logs.py logs/auth.log
```

Then scale up to your actual log files and set up automation.

**Questions?** Check the full documentation or examine the commented source code.

**Ready to automate?** Set up a cron job and alerting integration.

---

*ShadowScan v1.0.0 - Ready for Production Use* ✅
