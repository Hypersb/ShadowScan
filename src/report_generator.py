"""
Report Generator Module
Creates formatted terminal reports and exports results to JSON and CSV formats.
"""

import json
import csv
from typing import Dict, Any, List
from datetime import datetime
from pathlib import Path


class Colors:
    """ANSI color codes for terminal output."""
    RESET = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    
    # Foreground colors
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    
    # Background colors
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    
    @staticmethod
    def disable():
        """Disable colors (useful for testing)."""
        Colors.RESET = ''
        Colors.BOLD = ''
        Colors.UNDERLINE = ''
        Colors.RED = ''
        Colors.GREEN = ''
        Colors.YELLOW = ''
        Colors.BLUE = ''
        Colors.MAGENTA = ''
        Colors.CYAN = ''
        Colors.WHITE = ''
        Colors.BG_RED = ''
        Colors.BG_GREEN = ''
        Colors.BG_YELLOW = ''


class ReportGenerator:
    """Generates various report formats from analysis results."""
    
    @staticmethod
    def generate_terminal_report(analysis_result: Any) -> str:
        """
        Generate a professionally formatted terminal report with colors.
        
        Args:
            analysis_result: AnalysisResult object from analyzer
            
        Returns:
            Formatted string report
        """
        report = []
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Header
        report.append("")
        report.append(f"{Colors.BOLD}{Colors.CYAN}{'='*80}")
        report.append(f"{Colors.BOLD}{Colors.CYAN}  SHADOWSCAN REPORT - Suspicious Activity Detection")
        report.append(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        report.append(f"\n{Colors.BLUE}Generated: {timestamp}{Colors.RESET}\n")
        
        # Failed Login Attempts
        report.append(f"\n{Colors.BOLD}{Colors.RED}[!] FAILED LOGIN ATTEMPTS{Colors.RESET}")
        report.append(f"{Colors.RED}{'-'*80}{Colors.RESET}")
        
        if analysis_result.failed_logins:
            failed_login_summary = sorted(
                analysis_result.failed_logins.items(),
                key=lambda x: x[1],
                reverse=True
            )
            report.append(f"\n{Colors.YELLOW}Total unique users with failed logins: {len(analysis_result.failed_logins)}{Colors.RESET}")
            report.append(f"{Colors.YELLOW}Total failed login attempts: {sum(analysis_result.failed_logins.values())}{Colors.RESET}\n")
            
            for username, count in failed_login_summary[:10]:  # Top 10
                report.append(f"  {Colors.RED}●{Colors.RESET} {Colors.BOLD}{username}{Colors.RESET}: {Colors.RED}{count}{Colors.RESET} attempts")
        else:
            report.append(f"\n{Colors.GREEN}✓ No failed login attempts detected.{Colors.RESET}")
        
        # 404 Errors
        report.append(f"\n\n{Colors.BOLD}{Colors.YELLOW}[!] HTTP 404 ERRORS{Colors.RESET}")
        report.append(f"{Colors.YELLOW}{'-'*80}{Colors.RESET}")
        
        if analysis_result.http_404_errors:
            error_summary = sorted(
                analysis_result.http_404_errors.items(),
                key=lambda x: x[1],
                reverse=True
            )
            report.append(f"\n{Colors.YELLOW}Total IPs with 404 errors: {len(analysis_result.http_404_errors)}{Colors.RESET}")
            report.append(f"{Colors.YELLOW}Total 404 errors: {sum(analysis_result.http_404_errors.values())}{Colors.RESET}\n")
            
            for ip, count in error_summary[:10]:  # Top 10
                report.append(f"  {Colors.YELLOW}●{Colors.RESET} {Colors.BOLD}{ip}{Colors.RESET}: {Colors.YELLOW}{count}{Colors.RESET} errors")
        else:
            report.append(f"\n{Colors.GREEN}✓ No 404 errors detected.{Colors.RESET}")
        
        # High Frequency IPs
        report.append(f"\n\n{Colors.BOLD}{Colors.RED}[!] HIGH REQUEST FREQUENCY IPs (Potential DoS/Scanning){Colors.RESET}")
        report.append(f"{Colors.RED}{'-'*80}{Colors.RESET}")
        
        if analysis_result.high_frequency_ips:
            freq_summary = sorted(
                analysis_result.high_frequency_ips.items(),
                key=lambda x: x[1],
                reverse=True
            )
            report.append(f"\n{Colors.RED}Total suspicious IPs: {len(analysis_result.high_frequency_ips)}{Colors.RESET}\n")
            
            for ip, count in freq_summary[:10]:  # Top 10
                threat_level = "CRITICAL" if count > 500 else "HIGH" if count > 200 else "MEDIUM"
                color = Colors.BG_RED if count > 500 else Colors.RED
                report.append(f"  {color}●{Colors.RESET} {Colors.BOLD}{ip}{Colors.RESET}: {Colors.RED}{count}{Colors.RESET} requests [{threat_level}]")
        else:
            report.append(f"\n{Colors.GREEN}✓ No high-frequency IPs detected.{Colors.RESET}")
        
        # Suspicious User Agents
        report.append(f"\n\n{Colors.BOLD}{Colors.MAGENTA}[!] SUSPICIOUS USER AGENTS{Colors.RESET}")
        report.append(f"{Colors.MAGENTA}{'-'*80}{Colors.RESET}")
        
        if analysis_result.suspicious_user_agents:
            agent_summary = sorted(
                analysis_result.suspicious_user_agents.items(),
                key=lambda x: x[1],
                reverse=True
            )
            report.append(f"\n{Colors.MAGENTA}Total unique suspicious user agents: {len(analysis_result.suspicious_user_agents)}{Colors.RESET}")
            report.append(f"{Colors.MAGENTA}Total requests with suspicious agents: {sum(analysis_result.suspicious_user_agents.values())}{Colors.RESET}\n")
            
            for agent, count in agent_summary[:10]:  # Top 10
                truncated_agent = agent[:60] + "..." if len(agent) > 60 else agent
                report.append(f"  {Colors.MAGENTA}●{Colors.RESET} {Colors.BOLD}{truncated_agent}{Colors.RESET}: {Colors.MAGENTA}{count}{Colors.RESET} requests")
        else:
            report.append(f"\n{Colors.GREEN}✓ No suspicious user agents detected.{Colors.RESET}")
        
        # Summary Section
        report.append(f"\n\n{Colors.BOLD}{Colors.CYAN}SUMMARY{Colors.RESET}")
        report.append(f"{Colors.CYAN}{'-'*80}{Colors.RESET}")
        
        total_issues = (
            len(analysis_result.failed_logins) +
            len(analysis_result.http_404_errors) +
            len(analysis_result.high_frequency_ips) +
            len(analysis_result.suspicious_user_agents)
        )
        
        if total_issues == 0:
            report.append(f"\n{Colors.GREEN}{Colors.BOLD}✓ No suspicious activity detected!{Colors.RESET}\n")
        else:
            report.append(f"\n{Colors.RED}Total suspicious entities detected: {total_issues}{Colors.RESET}")
            report.append(f"{Colors.YELLOW}Recommendations:{Colors.RESET}")
            report.append(f"  1. Review failed login attempts and block suspicious IPs")
            report.append(f"  2. Investigate high-frequency requests (potential DoS)")
            report.append(f"  3. Check suspicious user agents for scanning/exploitation attempts")
            report.append(f"  4. Export results and share with security team\n")
        
        report.append(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}\n")
        
        return '\n'.join(report)
    
    @staticmethod
    def export_to_json(analysis_result: Any, output_path: str = None) -> str:
        """
        Export analysis results to JSON format.
        
        Args:
            analysis_result: AnalysisResult object from analyzer
            output_path: Path to save JSON file (default: suspicious_activity.json)
            
        Returns:
            Path to generated JSON file
        """
        if output_path is None:
            output_path = "suspicious_activity.json"
        
        # Ensure output directory exists
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        
        export_data = {
            'timestamp': datetime.now().isoformat(),
            'summary': {
                'failed_logins_count': len(analysis_result.failed_logins),
                'failed_logins_total': sum(analysis_result.failed_logins.values()),
                'http_404_ips_count': len(analysis_result.http_404_errors),
                'http_404_total': sum(analysis_result.http_404_errors.values()),
                'high_frequency_ips_count': len(analysis_result.high_frequency_ips),
                'suspicious_user_agents_count': len(analysis_result.suspicious_user_agents),
            },
            'failed_login_attempts': {
                'by_username': analysis_result.failed_logins,
                'details': analysis_result.failed_login_details[:100]  # Limit details
            },
            'http_404_errors': {
                'by_ip': analysis_result.http_404_errors,
                'details': analysis_result.http_404_details[:100]  # Limit details
            },
            'high_frequency_ips': analysis_result.high_frequency_ips,
            'suspicious_user_agents': {
                'by_agent': analysis_result.suspicious_user_agents,
                'details': analysis_result.suspicious_user_agent_details[:100]  # Limit details
            }
        }
        
        with open(output_path, 'w') as f:
            json.dump(export_data, f, indent=2)
        
        return output_path
    
    @staticmethod
    def export_to_csv(analysis_result: Any, output_path: str = None) -> str:
        """
        Export flagged IPs and counts to CSV format.
        
        Args:
            analysis_result: AnalysisResult object from analyzer
            output_path: Path to save CSV file (default: flagged_ips.csv)
            
        Returns:
            Path to generated CSV file
        """
        if output_path is None:
            output_path = "flagged_ips.csv"
        
        # Ensure output directory exists
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        
        # Compile all IPs with their threat indicators
        ip_threats = {}
        
        # Add high frequency IPs
        for ip, count in analysis_result.high_frequency_ips.items():
            if ip not in ip_threats:
                ip_threats[ip] = {
                    'failed_logins': 0,
                    '404_errors': 0,
                    'high_frequency_requests': count,
                    'threats': []
                }
            else:
                ip_threats[ip]['high_frequency_requests'] = count
            ip_threats[ip]['threats'].append('HIGH_FREQUENCY')
        
        # Add IPs with failed logins
        failed_login_ips = {}
        for detail in analysis_result.failed_login_details:
            ip = detail['ip']
            failed_login_ips[ip] = failed_login_ips.get(ip, 0) + 1
        
        for ip, count in failed_login_ips.items():
            if ip not in ip_threats:
                ip_threats[ip] = {
                    'failed_logins': count,
                    '404_errors': 0,
                    'high_frequency_requests': 0,
                    'threats': []
                }
            else:
                ip_threats[ip]['failed_logins'] = count
            if 'FAILED_LOGIN' not in ip_threats[ip]['threats']:
                ip_threats[ip]['threats'].append('FAILED_LOGIN')
        
        # Add IPs with 404 errors
        for ip, count in analysis_result.http_404_errors.items():
            if ip not in ip_threats:
                ip_threats[ip] = {
                    'failed_logins': 0,
                    '404_errors': count,
                    'high_frequency_requests': 0,
                    'threats': []
                }
            else:
                ip_threats[ip]['404_errors'] = count
            if 'HTTP_404' not in ip_threats[ip]['threats']:
                ip_threats[ip]['threats'].append('HTTP_404')
        
        # Write CSV file
        with open(output_path, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['IP Address', 'Failed Logins', '404 Errors', 'High Frequency Requests', 'Threat Types', 'Risk Level'])
            
            for ip in sorted(ip_threats.keys()):
                threat_data = ip_threats[ip]
                threat_count = len(threat_data['threats'])
                
                # Determine risk level
                if threat_count >= 2:
                    risk = 'CRITICAL'
                elif threat_data['high_frequency_requests'] > 500:
                    risk = 'HIGH'
                elif threat_data['failed_logins'] > 50 or threat_data['404_errors'] > 50:
                    risk = 'MEDIUM'
                else:
                    risk = 'LOW'
                
                writer.writerow([
                    ip,
                    threat_data['failed_logins'],
                    threat_data['404_errors'],
                    threat_data['high_frequency_requests'],
                    ', '.join(threat_data['threats']),
                    risk
                ])
        
        return output_path
