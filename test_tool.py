#!/usr/bin/env python3
"""
Test Script for Log Analysis Tool
Demonstrates all features of the log analysis tool with sample data.
"""

import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from log_parser import LogParser, AuthLogEntry
from log_analyzer import LogAnalyzer
from report_generator import ReportGenerator, Colors


def print_section(title: str):
    """Print a formatted section header."""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}")
    print(f"{Colors.BOLD}{Colors.CYAN}  {title}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}\n")


def test_auth_log_parsing():
    """Test authentication log parsing."""
    print_section("TEST 1: Authentication Log Parsing")
    
    auth_content = """Nov 21 10:15:23 server sshd[2341]: Failed password for invalid user admin from 192.168.1.100 port 54321 ssh2
Nov 21 10:19:10 server sshd[2352]: Accepted password for user ubuntu from 192.168.1.102 port 56001 ssh2
Nov 21 10:20:01 server sshd[2355]: Failed password for invalid user oracle from 192.168.1.103 port 57001 ssh2"""
    
    entries = LogParser.parse_auth_log(auth_content)
    
    print(f"Parsed {len(entries)} entries:")
    for entry in entries:
        status_color = Colors.RED if entry.status == 'failed' else Colors.GREEN
        print(f"  {status_color}●{Colors.RESET} {entry.timestamp} | {Colors.BOLD}{entry.username or 'unknown'}{Colors.RESET} | {entry.ip} | [{entry.status}]")


def test_nginx_log_parsing():
    """Test nginx log parsing."""
    print_section("TEST 2: Nginx Access Log Parsing")
    
    nginx_content = """192.168.1.50 - - [21/Nov/2025:10:00:00 +0000] "GET /index.html HTTP/1.1" 200 1024 "-" "Mozilla/5.0"
192.168.1.200 - - [21/Nov/2025:10:02:00 +0000] "GET /admin.php HTTP/1.1" 404 512 "-" "sqlmap/1.8.2"
192.168.1.200 - - [21/Nov/2025:10:02:05 +0000] "GET /config.php HTTP/1.1" 404 512 "-" "sqlmap/1.8.2"
192.168.1.201 - - [21/Nov/2025:10:03:00 +0000] "GET /robots.txt HTTP/1.1" 404 512 "-" "curl/7.64.1" """
    
    entries = LogParser.parse_nginx_log(nginx_content)
    
    print(f"Parsed {len(entries)} entries:")
    for entry in entries:
        status_color = Colors.RED if entry.status_code == 404 else Colors.GREEN
        print(f"  {status_color}●{Colors.RESET} {entry.ip} | {entry.method} {entry.path} | Status: {entry.status_code} | {Colors.YELLOW}{entry.user_agent[:50]}{Colors.RESET}")


def test_log_type_detection():
    """Test automatic log type detection."""
    print_section("TEST 3: Log Type Detection")
    
    auth_sample = "Nov 21 10:15:23 server sshd[2341]: Failed password for invalid user admin from 192.168.1.100"
    nginx_sample = '192.168.1.50 - - [21/Nov/2025:10:00:00 +0000] "GET /index.html HTTP/1.1" 200 1024'
    unknown_sample = "Some random log entry that doesn't match any known format"
    
    samples = [
        ("Auth Log", auth_sample),
        ("Nginx Log", nginx_sample),
        ("Unknown Log", unknown_sample)
    ]
    
    for name, sample in samples:
        detected = LogParser.detect_log_type(sample)
        color = Colors.GREEN if detected != 'unknown' else Colors.YELLOW
        print(f"  {color}●{Colors.RESET} {name:15} → Detected as: {Colors.BOLD}{detected.upper()}{Colors.RESET}")


def test_suspicious_activity_detection():
    """Test detection of suspicious activity."""
    print_section("TEST 4: Suspicious Activity Detection")
    
    # Create sample auth entries
    auth_entries = [
        AuthLogEntry(
            timestamp="Nov 21 10:15:23",
            hostname="server",
            process="sshd",
            message="Failed password for user admin",
            ip="192.168.1.100",
            username="admin",
            status="failed"
        ) for _ in range(15)
    ]
    
    # Add some successful logins
    auth_entries.extend([
        AuthLogEntry(
            timestamp="Nov 21 10:15:23",
            hostname="server",
            process="sshd",
            message="Accepted password for user ubuntu",
            ip="192.168.1.102",
            username="ubuntu",
            status="success"
        ) for _ in range(3)
    ])
    
    # Analyze
    results = LogAnalyzer.analyze_auth_logs(auth_entries)
    
    print("Analysis Results:")
    print(f"  {Colors.RED}●{Colors.RESET} Failed login attempts: {Colors.BOLD}{len(results.failed_logins)}{Colors.RESET} unique users")
    print(f"  {Colors.RED}●{Colors.RESET} Total failed attempts: {Colors.BOLD}{sum(results.failed_logins.values())}{Colors.RESET}")
    
    if results.failed_logins:
        for username, count in results.failed_logins.items():
            print(f"      → {Colors.YELLOW}{username}{Colors.RESET}: {count} attempts")


def test_with_sample_files():
    """Test with actual sample log files."""
    print_section("TEST 5: Full Analysis with Sample Files")
    
    auth_log_path = Path('logs/auth.log')
    nginx_log_path = Path('logs/nginx_access.log')
    
    if auth_log_path.exists():
        print(f"{Colors.BLUE}[*] Analyzing auth.log...{Colors.RESET}")
        with open(auth_log_path) as f:
            auth_content = f.read()
        
        entries = LogParser.parse_auth_log(auth_content)
        results = LogAnalyzer.analyze_auth_logs(entries)
        
        print(f"{Colors.GREEN}✓ Parsed {len(entries)} entries{Colors.RESET}")
        print(f"  Failed login attempts: {sum(results.failed_logins.values())}")
        print(f"  Unique users: {len(results.failed_logins)}")
        print(f"  High-frequency IPs: {len(results.high_frequency_ips)}")
    
    if nginx_log_path.exists():
        print(f"\n{Colors.BLUE}[*] Analyzing nginx_access.log...{Colors.RESET}")
        with open(nginx_log_path) as f:
            nginx_content = f.read()
        
        entries = LogParser.parse_nginx_log(nginx_content)
        results = LogAnalyzer.analyze_nginx_logs(entries)
        
        print(f"{Colors.GREEN}✓ Parsed {len(entries)} entries{Colors.RESET}")
        print(f"  404 errors: {sum(results.http_404_errors.values())}")
        print(f"  IPs with 404s: {len(results.http_404_errors)}")
        print(f"  Suspicious user agents: {len(results.suspicious_user_agents)}")
        print(f"  Total suspicious requests: {sum(results.suspicious_user_agents.values())}")


def run_all_tests():
    """Run all tests."""
    print(f"\n{Colors.BOLD}{Colors.CYAN}")
    print("╔════════════════════════════════════════════════════════════════════════════════╗")
    print("║         LOG ANALYSIS TOOL - COMPREHENSIVE TEST SUITE                          ║")
    print("╚════════════════════════════════════════════════════════════════════════════════╝")
    print(f"{Colors.RESET}")
    
    try:
        test_auth_log_parsing()
        test_nginx_log_parsing()
        test_log_type_detection()
        test_suspicious_activity_detection()
        test_with_sample_files()
        
        print_section("ALL TESTS COMPLETED SUCCESSFULLY")
        print(f"{Colors.GREEN}{Colors.BOLD}✓ All test cases passed!{Colors.RESET}")
        print(f"\n{Colors.BLUE}To run full analysis, use:{Colors.RESET}")
        print(f"  python3 analyze_logs.py logs/auth.log")
        print(f"  python3 analyze_logs.py logs/nginx_access.log\n")
        
    except Exception as e:
        print(f"\n{Colors.RED}{Colors.BOLD}✗ Test failed: {e}{Colors.RESET}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    run_all_tests()
