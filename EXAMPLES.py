#!/usr/bin/env python3
"""
Usage Examples for Log Analysis Tool
Real-world scenarios and example commands
"""

"""
═══════════════════════════════════════════════════════════════════════════════
EXAMPLE 1: Basic Analysis of Sample Logs
═══════════════════════════════════════════════════════════════════════════════

To analyze the included sample logs:

    cd "ShadowScan"
    python3 analyze_logs.py logs/auth.log
    python3 analyze_logs.py logs/nginx_access.log

Expected Output:
    - Colored terminal report with findings
    - JSON report saved to output/suspicious_activity.json
    - CSV report saved to output/flagged_ips.csv

═══════════════════════════════════════════════════════════════════════════════
EXAMPLE 2: Analyzing Real System Logs
═══════════════════════════════════════════════════════════════════════════════

To analyze real system authentication logs (requires appropriate permissions):

    # Linux/macOS - analyze auth.log
    python3 analyze_logs.py /var/log/auth.log --output-dir ./security_analysis

    # On systems with sudo
    sudo python3 analyze_logs.py /var/log/auth.log --output-dir ./security_analysis

    # Nginx access log
    python3 analyze_logs.py /var/log/nginx/access.log --output-dir ./web_security

This will:
    1. Parse all authentication attempts
    2. Identify failed login patterns
    3. Generate security reports
    4. Flag suspicious IPs

═══════════════════════════════════════════════════════════════════════════════
EXAMPLE 3: Batch Analysis of Multiple Logs
═══════════════════════════════════════════════════════════════════════════════

Analyze multiple log files in sequence:

    #!/bin/bash
    # analyze_all.sh
    
    SCRIPT="analyze_logs.py"
    OUTPUT_DIR="./analysis_$(date +%Y%m%d_%H%M%S)"
    
    mkdir -p "$OUTPUT_DIR"
    
    # Analyze authentication logs
    python3 "$SCRIPT" /var/log/auth.log \
        --output-dir "$OUTPUT_DIR/auth"
    
    # Analyze nginx access logs
    python3 "$SCRIPT" /var/log/nginx/access.log \
        --output-dir "$OUTPUT_DIR/nginx"
    
    # Analyze other web servers
    python3 "$SCRIPT" /var/log/apache2/access.log \
        --output-dir "$OUTPUT_DIR/apache"
    
    echo "Analysis complete in $OUTPUT_DIR"

═══════════════════════════════════════════════════════════════════════════════
EXAMPLE 4: Daily Automated Security Monitoring
═══════════════════════════════════════════════════════════════════════════════

Set up cron job for daily log analysis:

    # Add to crontab (crontab -e)
    0 1 * * * cd /home/user/Python\ Log\ Analysis && \
              python3 analyze_logs.py /var/log/auth.log \
              --output-dir ./daily_reports/$(date +\%Y\%m\%d) && \
              mail -s "Daily Log Analysis Report" admin@example.com < \
              ./daily_reports/$(date +\%Y\%m\%d)/suspicious_activity.json

This runs analysis daily at 1 AM and emails the results.

═══════════════════════════════════════════════════════════════════════════════
EXAMPLE 5: Finding Brute Force Attack Sources
═══════════════════════════════════════════════════════════════════════════════

To identify and block IPs performing brute force attacks:

    # Run analysis
    python3 analyze_logs.py /var/log/auth.log --output-dir ./bruteforce_check

    # View suspicious IPs
    grep "FAILED_LOGIN\|CRITICAL\|HIGH" ./bruteforce_check/flagged_ips.csv

    # Extract IPs for firewall blocking
    grep "CRITICAL\|HIGH" ./bruteforce_check/flagged_ips.csv | \
        cut -d, -f1 | \
        grep -v "IP Address" > /tmp/block_ips.txt

    # Create firewall rules (example for iptables)
    while read ip; do
        sudo iptables -I INPUT -s "$ip" -j DROP
    done < /tmp/block_ips.txt

═══════════════════════════════════════════════════════════════════════════════
EXAMPLE 6: Detecting Web Scanner Activity
═══════════════════════════════════════════════════════════════════════════════

To detect and block web scanners:

    # Analyze web server logs
    python3 analyze_logs.py /var/log/nginx/access.log --output-dir ./scanner_check

    # View suspicious user agents (potential scanners)
    cat ./scanner_check/suspicious_activity.json | grep -i "user_agent"

    # Block scanner IPs
    grep "sqlmap\|nikto\|nmap\|nessus" ./scanner_check/flagged_ips.csv | \
        cut -d, -f1 | xargs -I {} echo "location { deny {}; }"

    # Add to nginx configuration for blocking

═══════════════════════════════════════════════════════════════════════════════
EXAMPLE 7: Comparing Logs Over Time
═══════════════════════════════════════════════════════════════════════════════

Track new threats appearing in logs:

    #!/bin/bash
    # compare_logs.sh
    
    TODAY=$(date +%Y%m%d)
    YESTERDAY=$(date -d yesterday +%Y%m%d)
    
    # Analyze today's logs
    python3 analyze_logs.py /var/log/nginx/access.log \
        --output-dir ./logs/$TODAY
    
    # Compare with yesterday
    echo "=== NEW THREATS TODAY ==="
    comm -13 \
        <(sort ./logs/$YESTERDAY/flagged_ips.csv) \
        <(sort ./logs/$TODAY/flagged_ips.csv)

═══════════════════════════════════════════════════════════════════════════════
EXAMPLE 8: Integration with SIEM Systems
═══════════════════════════════════════════════════════════════════════════════

Export to Splunk or ELK Stack:

    # Generate JSON report
    python3 analyze_logs.py /var/log/auth.log --output-dir ./siem_export

    # Upload to Splunk HTTP Event Collector (HEC)
    curl -k https://splunk.example.com:8088/services/collector \
        -H "Authorization: Splunk your-token-here" \
        -d @./siem_export/suspicious_activity.json

    # Or send to ELK via Logstash
    cat ./siem_export/suspicious_activity.json | \
        logstash -f logstash_config.conf

═══════════════════════════════════════════════════════════════════════════════
EXAMPLE 9: Custom Threshold Modification
═══════════════════════════════════════════════════════════════════════════════

To adjust detection sensitivity for your environment:

    Edit src/log_analyzer.py:

    # Make detection more sensitive (lower threshold)
    HIGH_FREQUENCY_THRESHOLD = 50  # Default: 100

    # Add custom suspicious patterns
    SUSPICIOUS_USER_AGENTS = [
        'sqlmap',
        'nikto',
        'your_custom_bot',  # Add your pattern here
    ]

    Then run: python3 analyze_logs.py logs/auth.log

═══════════════════════════════════════════════════════════════════════════════
EXAMPLE 10: Generate Reports for Management
═══════════════════════════════════════════════════════════════════════════════

Create a comprehensive security summary:

    #!/bin/bash
    # generate_report.sh
    
    OUTPUT="./security_report_$(date +%Y%m%d).txt"
    
    {
        echo "SECURITY ANALYSIS REPORT - $(date)"
        echo "========================================"
        echo ""
        echo "### AUTHENTICATION LOG ANALYSIS ###"
        python3 analyze_logs.py /var/log/auth.log --output-dir ./temp_auth --no-color
        cat ./temp_auth/suspicious_activity.json | python3 -m json.tool
        
        echo ""
        echo "### WEB SERVER LOG ANALYSIS ###"
        python3 analyze_logs.py /var/log/nginx/access.log --output-dir ./temp_web --no-color
        cat ./temp_web/suspicious_activity.json | python3 -m json.tool
        
        echo ""
        echo "### FLAGGED IPs REQUIRING ACTION ###"
        cat ./temp_web/flagged_ips.csv
        
    } > "$OUTPUT"
    
    echo "Report saved to: $OUTPUT"

═══════════════════════════════════════════════════════════════════════════════
EXAMPLE 11: Real-Time Log Monitoring
═══════════════════════════════════════════════════════════════════════════════

Monitor logs continuously:

    #!/bin/bash
    # monitor_logs.sh
    
    while true; do
        echo "Analyzing at $(date)..."
        python3 analyze_logs.py /var/log/auth.log \
            --output-dir ./realtime_analysis
        
        # Check for critical threats
        if grep -q "CRITICAL" ./realtime_analysis/flagged_ips.csv; then
            echo "ALERT: Critical threats detected!"
            # Send alert (email, Slack, etc)
        fi
        
        sleep 3600  # Run every hour
    done

═══════════════════════════════════════════════════════════════════════════════
EXAMPLE 12: Custom Log Format Support
═══════════════════════════════════════════════════════════════════════════════

To add support for custom log formats:

    Edit src/log_parser.py and add:

    # New pattern for custom log format
    CUSTOM_LOG_PATTERN = re.compile(
        r"(?P<timestamp>...) (?P<ip>\\d+\\.\\d+\\.\\d+\\.\\d+) (?P<message>.*)"
    )

    @staticmethod
    def parse_custom_log(log_content: str):
        entries = []
        for line in log_content.strip().split('\\n'):
            match = LogParser.CUSTOM_LOG_PATTERN.match(line)
            if match:
                # Process match
                pass
        return entries

═══════════════════════════════════════════════════════════════════════════════
"""

if __name__ == '__main__':
    print(__doc__)
