# 🚀 ShadowScan - Complete User Guide

## Welcome! 👋

You now have a **professional-grade log analysis tool** ready to use. This guide will help you get started in minutes.

---

## ⚡ Quick Start (5 Minutes)

### 1. Navigate to Project
```bash
cd "ShadowScan"
```

### 2. Run Tests (Optional but recommended)
```bash
python3 test_tool.py
```
All tests should pass ✓

### 3. Analyze Sample Logs
```bash
# Try auth.log
python3 analyze_logs.py logs/auth.log

# Try nginx log
python3 analyze_logs.py logs/nginx_access.log
```

### 4. Check the Output
- Look at the colored terminal report
- Check `output/suspicious_activity.json` for detailed data
- Check `output/flagged_ips.csv` for IP spreadsheet

**That's it! You're ready to go.**

---

## 📖 Complete Feature Tour

### What This Tool Does

1. **Reads Log Files** 
   - Supports: Linux auth.log, Nginx access logs
   - Auto-detects format
   - Handles large files efficiently

2. **Detects Threats**
   - ❌ Failed login attempts (brute force)
   - ❌ HTTP 404 errors (reconnaissance)
   - ❌ High-frequency requests (DoS/DDoS)
   - ❌ Suspicious user agents (scanners/tools)

3. **Generates Reports**
   - 🎨 Colored terminal summary
   - 📊 JSON export (detailed)
   - 📋 CSV export (spreadsheet-ready)

4. **Provides Recommendations**
   - 🔒 Actionable security advice
   - 🚨 Risk level ratings
   - 📈 Trend analysis

---

## 🎯 Real-World Usage Examples

### Example 1: Check Your SSH for Attacks
```bash
python3 analyze_logs.py /var/log/auth.log --output-dir ~/security_check
```

**What it tells you:**
- Who tried to hack in (usernames)
- Where they came from (IPs)
- How many attempts they made
- Which accounts are being targeted

**Action:** Block the malicious IPs in your firewall

---

### Example 2: Check Your Web Server
```bash
python3 analyze_logs.py /var/log/nginx/access.log --output-dir ~/web_check
```

**What it tells you:**
- Who's doing reconnaissance (scanning tools)
- What they're looking for (404 paths)
- Which IPs are attacking
- What scanning tools they use (sqlmap, nikto, etc.)

**Action:** Block them before they find vulnerabilities

---

### Example 3: Detect DoS Attacks
```bash
python3 analyze_logs.py /var/log/nginx/access.log --output-dir ~/ddos_check
```

**What it tells you:**
- Which IPs are making too many requests
- How many requests per IP
- Potential DDoS sources

**Action:** Enable rate limiting or block the IPs

---

### Example 4: Daily Security Monitoring
```bash
# Add to your cron job (runs daily at 1 AM)
0 1 * * * cd ~/Python\ Log\ Analysis && \
          python3 analyze_logs.py /var/log/auth.log \
          --output-dir ~/security_reports/$(date +\%Y\%m\%d)
```

**Benefit:** Automatic daily security reports with history

---

## 🔍 Understanding the Output

### Terminal Report (What You See)

```
[!] FAILED LOGIN ATTEMPTS
─────────────────────────────────────
Total unique users: 6
Total failed attempts: 26

  ● admin: 7 attempts
  ● test: 5 attempts
```

**Translation:**
- 6 different usernames were attacked
- 26 total failed login attempts made
- "admin" was attacked 7 times most

**What to do:** Block the IPs making failed attempts

---

### JSON Report (suspicious_activity.json)

```json
{
  "summary": {
    "failed_logins_count": 6,
    "failed_logins_total": 26,
    "http_404_ips_count": 3
  },
  "failed_login_attempts": {
    "by_username": {"admin": 7, "test": 5}
  }
}
```

**Use for:**
- Detailed analysis
- SIEM/security tools integration
- Automated alerting
- Historical tracking

---

### CSV Report (flagged_ips.csv)

```csv
IP Address,Failed Logins,404 Errors,Risk Level
192.168.1.100,7,0,MEDIUM
192.168.1.200,0,5,LOW
```

**Use for:**
- Excel/Google Sheets analysis
- Firewall rule generation
- Management reports
- Easy sharing

---

## 🛡️ Security Actions to Take

### If You See Failed Logins
```bash
# 1. Extract malicious IPs
grep "FAILED_LOGIN" output/flagged_ips.csv | cut -d, -f1

# 2. Block them in firewall
sudo iptables -I INPUT -s 192.168.1.100 -j DROP

# 3. Reset compromised passwords
passwd username
```

### If You See 404 Errors + Suspicious Agents
```bash
# 1. Identify the scanner
cat output/suspicious_activity.json | grep -i "user_agent"

# 2. Update WAF rules
# Add IP to nginx deny list or WAF blocklist

# 3. Review what they scanned
cat output/suspicious_activity.json | grep -i "path"
```

### If You See High Frequency IPs
```bash
# 1. Check if it's legitimate (CDN, monitoring, etc.)
whois 192.168.1.230

# 2. If malicious, rate-limit
# Add to nginx rate limiting config

# 3. Block if needed
# Add firewall rule for this IP
```

---

## 📚 Documentation Files Explained

### INDEX.md (START HERE!)
- Complete project overview
- File structure
- Quick navigation
- Statistics

### PROJECT_SUMMARY.md
- What's included
- Features checklist
- Architecture diagram
- Development notes

### README.md (DETAILED)
- Full feature documentation
- Installation guide
- Advanced usage
- Regex patterns
- Troubleshooting

### QUICKREF.md (CHEAT SHEET)
- Common commands
- Example scenarios
- Quick answers

### EXAMPLES.py
- 12 real-world scenarios
- Copy-paste ready commands
- Integration examples

---

## ⚙️ Customization Guide

### Change Detection Sensitivity

Edit `src/log_analyzer.py`:

```python
# Make detection more sensitive
HIGH_FREQUENCY_THRESHOLD = 50  # Lower = more alerts (default: 100)

# Add custom suspicious tools
SUSPICIOUS_USER_AGENTS = [
    'sqlmap',
    'nikto',
    'my_custom_scanner',  # Add here
]
```

Then rerun analysis to see more detections.

---

### Add Custom Log Format

Edit `src/log_parser.py`:

```python
# Add your regex pattern
MY_CUSTOM_PATTERN = re.compile(r"YOUR_REGEX_HERE")

# Add parsing function
@staticmethod
def parse_my_custom_log(log_content: str):
    # Your parsing logic
    pass
```

---

## 🐛 Troubleshooting

### Problem: "Log file not found"
**Solution:** Make sure the path is correct
```bash
# Check file exists
ls -l /var/log/auth.log

# Use absolute path
python3 analyze_logs.py /var/log/auth.log
```

### Problem: "Could not detect log type"
**Solution:** Log format doesn't match auth.log or nginx format
- Check first few lines: `head logs/auth.log`
- See if format matches samples: `head logs/auth.log`
- Try with test files first: `python3 analyze_logs.py logs/auth.log`

### Problem: "No suspicious activity found"
**Solution:** Either logs are clean or threshold is too high
- Run on sample logs first to verify: `python3 analyze_logs.py logs/nginx_access.log`
- Lower the threshold in `src/log_analyzer.py`
- Check logs actually contain data: `wc -l logs/auth.log`

### Problem: Colors not working
**Solution:** Use --no-color flag
```bash
python3 analyze_logs.py logs/auth.log --no-color
```

---

## 🚀 Advanced Usage

### Analyze Multiple Files

```bash
#!/bin/bash
for log in /var/log/auth.log /var/log/nginx/access.log; do
  python3 analyze_logs.py "$log" --output-dir "./$(basename $log .log)_analysis"
done
```

### Send to SIEM (Splunk)

```bash
# Export JSON and send to Splunk HEC
curl -k https://splunk.example.com:8088/services/collector \
  -H "Authorization: Splunk YOUR_TOKEN" \
  -d @output/suspicious_activity.json
```

### Setup Email Alerts

```bash
# Add to cron and email results
python3 analyze_logs.py /var/log/auth.log --output-dir ./temp && \
mail -s "Security Alert" admin@example.com < ./temp/suspicious_activity.json
```

### Compare Logs Over Time

```bash
# Save current report
python3 analyze_logs.py /var/log/auth.log --output-dir ./today

# Compare with yesterday
diff ./yesterday/flagged_ips.csv ./today/flagged_ips.csv
```

---

## 📊 Sample Analysis Walkthrough

### Try It Now
```bash
python3 analyze_logs.py logs/nginx_access.log
```

### You'll See

**1. Log Detection**
```
✓ Detected log type: NGINX
✓ Parsed 43 log entries
```

**2. Threat Summary**
```
[!] HTTP 404 ERRORS
Total: 13 errors from 3 IPs

  ● 192.168.1.200: 5 errors (sqlmap scanner)
  ● 192.168.1.201: 4 errors (curl tool)
  ● 192.168.1.202: 4 errors (nikto scanner)

[!] SUSPICIOUS USER AGENTS
Total: 28 requests

  ● sqlmap/1.8.2: 5 requests (SQL injection tool)
  ● nikto/2.1.6: 5 requests (Web scanner)
  ● curl/7.64.1: 5 requests (Manual probing)
```

**3. Files Generated**
```
✓ JSON report saved: output/suspicious_activity.json
✓ CSV report saved: output/flagged_ips.csv
```

**4. What It Means**
- Someone is scanning your website
- They're using automated tools (sqlmap, nikto)
- They're looking for vulnerabilities
- Block these IPs immediately

---

## 💡 Pro Tips

1. **Run Regularly**
   - Daily for active servers
   - Weekly for less critical systems
   - After security incidents

2. **Compare Over Time**
   - Keep historical data
   - Look for trends
   - Detect new attackers

3. **Automate**
   - Use cron for daily scans
   - Send alerts on critical findings
   - Export to SIEM systems

4. **Tune Thresholds**
   - Start with defaults
   - Adjust based on your traffic
   - Find balance between sensitivity and false positives

5. **Cross-Reference**
   - Use WHOIS for IP info
   - Check user agent databases
   - Correlate across log sources

---

## 📞 Getting Help

1. **Read the Docs**
   - INDEX.md - Complete overview
   - README.md - Detailed documentation
   - QUICKREF.md - Quick answers

2. **Try Examples**
   - EXAMPLES.py - Real-world scenarios
   - Sample logs - Test the tool

3. **Run Tests**
   - test_tool.py - Verify installation
   - Try sample logs first

4. **Check Code Comments**
   - Every function is documented
   - Inline comments explain logic
   - Regex patterns explained

---

## 🎓 Learning Resources

### Python Concepts Used
- Regular expressions (regex)
- Dictionary aggregation
- Dataclasses
- File I/O
- JSON/CSV handling
- Command-line parsing
- Color output

### Security Concepts Covered
- Log analysis techniques
- Threat detection patterns
- Risk assessment
- Incident response
- SIEM integration

---

## 📈 Success Metrics

### How to Know It's Working

✓ **Tool detects threats in sample logs**
```bash
python3 analyze_logs.py logs/nginx_access.log
# Should show 9 suspicious entities
```

✓ **Files are generated correctly**
```bash
ls -la output/
# Should show JSON and CSV files
```

✓ **Real logs are analyzed**
```bash
python3 analyze_logs.py /var/log/auth.log
# Should show real threat data
```

---

## 🎉 You're All Set!

You now have a professional security analysis tool. Use it to:
- 🔒 Protect against brute force attacks
- 🚨 Detect web scanners
- 🛡️ Identify DoS attacks
- 📊 Generate security reports
- 🤖 Automate security monitoring

**Start with:**
```bash
python3 analyze_logs.py logs/auth.log
```

**Then try with your own logs:**
```bash
python3 analyze_logs.py /var/log/auth.log
```

**Questions?** Check the documentation files or review the code comments.

---

## 📋 Checklist for First Use

- [ ] Read this guide
- [ ] Run `python3 test_tool.py` to verify
- [ ] Analyze sample logs with `python3 analyze_logs.py logs/auth.log`
- [ ] Check the generated reports
- [ ] Read PROJECT_SUMMARY.md for overview
- [ ] Try with your own logs
- [ ] Set up automation with cron
- [ ] Save reports for historical tracking

---

**Version**: 1.0.0  
**Ready to Use**: Yes ✓  
**Python Required**: 3.7+  
**External Dependencies**: None  

**Happy analyzing! 🔍**
