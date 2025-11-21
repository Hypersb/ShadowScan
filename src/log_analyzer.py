"""
ShadowScan - Log Analysis Module
Performs various analyses on parsed logs to detect suspicious activity.
"""

from typing import Dict, List, Tuple, Any
from collections import defaultdict, Counter
from dataclasses import dataclass


@dataclass
class AnalysisResult:
    """Represents the complete analysis results."""
    failed_logins: Dict[str, int]
    failed_login_details: List[Dict[str, Any]]
    http_404_errors: Dict[str, int]
    http_404_details: List[Dict[str, Any]]
    high_frequency_ips: Dict[str, int]
    suspicious_user_agents: Dict[str, int]
    suspicious_user_agent_details: List[Dict[str, Any]]


class LogAnalyzer:
    """Analyzes parsed log entries for suspicious activity."""
    
    # Threshold for high request frequency (requests per IP)
    HIGH_FREQUENCY_THRESHOLD = 100
    
    # Suspicious user agent patterns
    SUSPICIOUS_USER_AGENTS = [
        'sqlmap',
        'nikto',
        'nmap',
        'masscan',
        'nessus',
        'openvas',
        'burp',
        'metasploit',
        'curl',
        'wget',
        'python-requests',
        'java',
        '360wzb',
        'scanner',
        'bot',
        'crawler',
        'spider',
        'scraper'
    ]
    
    @staticmethod
    def analyze_auth_logs(entries: List[Any]) -> AnalysisResult:
        """
        Analyze authentication log entries for suspicious activity.
        
        Args:
            entries: List of AuthLogEntry objects
            
        Returns:
            AnalysisResult object with analysis findings
        """
        failed_logins = defaultdict(int)
        failed_login_details = []
        ip_request_counts = defaultdict(int)
        
        # Count failed logins by username and IP
        for entry in entries:
            if entry.status == 'failed' and entry.username and entry.ip:
                failed_logins[entry.username] += 1
                ip_request_counts[entry.ip] += 1
                
                failed_login_details.append({
                    'username': entry.username,
                    'ip': entry.ip,
                    'timestamp': entry.timestamp
                })
        
        # Identify high frequency IPs (potential brute force attacks)
        high_frequency_ips = {
            ip: count for ip, count in ip_request_counts.items()
            if count >= LogAnalyzer.HIGH_FREQUENCY_THRESHOLD
        }
        
        return AnalysisResult(
            failed_logins=dict(failed_logins),
            failed_login_details=failed_login_details,
            http_404_errors={},
            http_404_details=[],
            high_frequency_ips=high_frequency_ips,
            suspicious_user_agents={},
            suspicious_user_agent_details=[]
        )
    
    @staticmethod
    def analyze_nginx_logs(entries: List[Any]) -> AnalysisResult:
        """
        Analyze nginx access log entries for suspicious activity.
        
        Args:
            entries: List of NginxLogEntry objects
            
        Returns:
            AnalysisResult object with analysis findings
        """
        http_404_errors = defaultdict(int)
        http_404_details = []
        ip_request_counts = defaultdict(int)
        suspicious_agents = defaultdict(int)
        suspicious_agent_details = []
        
        # Analyze each entry
        for entry in entries:
            # Count 404 errors by IP and path
            if entry.status_code == 404:
                http_404_errors[entry.ip] += 1
                http_404_details.append({
                    'ip': entry.ip,
                    'path': entry.path,
                    'timestamp': entry.timestamp,
                    'user_agent': entry.user_agent
                })
            
            # Count request frequency by IP
            ip_request_counts[entry.ip] += 1
            
            # Detect suspicious user agents
            user_agent_lower = entry.user_agent.lower()
            for suspicious_pattern in LogAnalyzer.SUSPICIOUS_USER_AGENTS:
                if suspicious_pattern in user_agent_lower:
                    suspicious_agents[entry.user_agent] += 1
                    suspicious_agent_details.append({
                        'ip': entry.ip,
                        'user_agent': entry.user_agent,
                        'timestamp': entry.timestamp,
                        'path': entry.path,
                        'status_code': entry.status_code
                    })
                    break
        
        # Identify high frequency IPs (potential DoS or scanning)
        high_frequency_ips = {
            ip: count for ip, count in ip_request_counts.items()
            if count >= LogAnalyzer.HIGH_FREQUENCY_THRESHOLD
        }
        
        return AnalysisResult(
            failed_logins={},
            failed_login_details=[],
            http_404_errors=dict(http_404_errors),
            http_404_details=http_404_details,
            high_frequency_ips=high_frequency_ips,
            suspicious_user_agents=dict(suspicious_agents),
            suspicious_user_agent_details=suspicious_agent_details
        )
    
    @staticmethod
    def combine_results(auth_results: AnalysisResult = None, nginx_results: AnalysisResult = None) -> AnalysisResult:
        """
        Combine results from multiple analysis runs.
        
        Args:
            auth_results: Results from auth log analysis
            nginx_results: Results from nginx log analysis
            
        Returns:
            Combined AnalysisResult object
        """
        combined_failed_logins = {}
        combined_failed_login_details = []
        combined_404_errors = {}
        combined_404_details = []
        combined_high_frequency_ips = {}
        combined_suspicious_agents = {}
        combined_suspicious_agent_details = []
        
        if auth_results:
            combined_failed_logins.update(auth_results.failed_logins)
            combined_failed_login_details.extend(auth_results.failed_login_details)
            combined_high_frequency_ips.update(auth_results.high_frequency_ips)
        
        if nginx_results:
            combined_404_errors.update(nginx_results.http_404_errors)
            combined_404_details.extend(nginx_results.http_404_details)
            combined_suspicious_agents.update(nginx_results.suspicious_user_agents)
            combined_suspicious_agent_details.extend(nginx_results.suspicious_user_agent_details)
            
            # Merge high frequency IPs from both sources
            for ip, count in nginx_results.high_frequency_ips.items():
                if ip in combined_high_frequency_ips:
                    combined_high_frequency_ips[ip] += count
                else:
                    combined_high_frequency_ips[ip] = count
        
        return AnalysisResult(
            failed_logins=combined_failed_logins,
            failed_login_details=combined_failed_login_details,
            http_404_errors=combined_404_errors,
            http_404_details=combined_404_details,
            high_frequency_ips=combined_high_frequency_ips,
            suspicious_user_agents=combined_suspicious_agents,
            suspicious_user_agent_details=combined_suspicious_agent_details
        )
