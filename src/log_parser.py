"""
Log Parser Module
Handles parsing of different log file formats (auth.log and nginx access logs)
using regex patterns to extract relevant information.
"""

import re
from typing import List, Dict, Tuple
from dataclasses import dataclass


@dataclass
class AuthLogEntry:
    """Represents a parsed authentication log entry."""
    timestamp: str
    hostname: str
    process: str
    message: str
    ip: str = None
    username: str = None
    status: str = None  # 'success', 'failed', etc.


@dataclass
class NginxLogEntry:
    """Represents a parsed nginx access log entry."""
    ip: str
    timestamp: str
    method: str
    path: str
    status_code: int
    bytes_sent: int
    user_agent: str


class LogParser:
    """Parser for various log file formats."""
    
    # Regex patterns for different log formats
    
    # Auth.log pattern: Nov 21 10:30:45 server sshd[1234]: Failed password for user from 192.168.1.1 port 22 ssh2
    AUTH_LOG_PATTERN = re.compile(
        r"(?P<timestamp>\w+ \d+ \d+:\d+:\d+)\s+"
        r"(?P<hostname>\S+)\s+"
        r"(?P<process>\w+)\[?\d*\]?:\s+"
        r"(?P<message>.*?)(?:\s+from\s+(?P<ip>\d+\.\d+\.\d+\.\d+))?"
    )
    
    # Failed login pattern: Failed password/publickey for user
    FAILED_LOGIN_PATTERN = re.compile(
        r"Failed\s+(?:password|publickey)\s+for\s+(?:invalid user\s+)?(?P<username>\S+)\s+from\s+(?P<ip>\d+\.\d+\.\d+\.\d+)"
    )
    
    # Successful login pattern: Accepted password/publickey for user
    SUCCESS_LOGIN_PATTERN = re.compile(
        r"Accepted\s+(?:password|publickey)\s+for\s+(?P<username>\S+)\s+from\s+(?P<ip>\d+\.\d+\.\d+\.\d+)"
    )
    
    # Nginx access log pattern: 192.168.1.1 - - [21/Nov/2025:10:30:45 +0000] "GET /index.html HTTP/1.1" 200 1024 "-" "Mozilla/5.0..."
    NGINX_LOG_PATTERN = re.compile(
        r"(?P<ip>\d+\.\d+\.\d+\.\d+)\s+"
        r"(?:\S+)\s+"
        r"(?:\S+)\s+"
        r"\[(?P<timestamp>[^\]]+)\]\s+"
        r'\"(?P<method>\w+)\s+(?P<path>\S+)\s+\S+\"\s+'
        r"(?P<status_code>\d{3})\s+"
        r"(?P<bytes_sent>\d+|-)\s+"
        r'\"(?P<referer>[^\"]*)\"\s+'
        r'\"(?P<user_agent>[^\"]*)'
    )
    
    @staticmethod
    def parse_auth_log(log_content: str) -> List[AuthLogEntry]:
        """
        Parse authentication log file.
        
        Args:
            log_content: Raw content of auth.log file
            
        Returns:
            List of AuthLogEntry objects
        """
        entries = []
        for line in log_content.strip().split('\n'):
            if not line:
                continue
                
            match = LogParser.AUTH_LOG_PATTERN.match(line)
            if match:
                entry = AuthLogEntry(
                    timestamp=match.group('timestamp'),
                    hostname=match.group('hostname'),
                    process=match.group('process'),
                    message=match.group('message'),
                    ip=match.group('ip') if match.group('ip') else None
                )
                
                # Determine login status
                if LogParser.FAILED_LOGIN_PATTERN.search(line):
                    entry.status = 'failed'
                    failed_match = LogParser.FAILED_LOGIN_PATTERN.search(line)
                    if failed_match:
                        entry.username = failed_match.group('username')
                        entry.ip = failed_match.group('ip')
                elif LogParser.SUCCESS_LOGIN_PATTERN.search(line):
                    entry.status = 'success'
                    success_match = LogParser.SUCCESS_LOGIN_PATTERN.search(line)
                    if success_match:
                        entry.username = success_match.group('username')
                        entry.ip = success_match.group('ip')
                
                entries.append(entry)
        
        return entries
    
    @staticmethod
    def parse_nginx_log(log_content: str) -> List[NginxLogEntry]:
        """
        Parse nginx access log file.
        
        Args:
            log_content: Raw content of nginx access.log file
            
        Returns:
            List of NginxLogEntry objects
        """
        entries = []
        for line in log_content.strip().split('\n'):
            if not line:
                continue
                
            match = LogParser.NGINX_LOG_PATTERN.match(line)
            if match:
                try:
                    entry = NginxLogEntry(
                        ip=match.group('ip'),
                        timestamp=match.group('timestamp'),
                        method=match.group('method'),
                        path=match.group('path'),
                        status_code=int(match.group('status_code')),
                        bytes_sent=int(match.group('bytes_sent')) if match.group('bytes_sent') != '-' else 0,
                        user_agent=match.group('user_agent')
                    )
                    entries.append(entry)
                except (ValueError, AttributeError):
                    # Skip malformed entries
                    continue
        
        return entries
    
    @staticmethod
    def detect_log_type(log_content: str) -> str:
        """
        Automatically detect log file type.
        
        Args:
            log_content: Raw content of log file
            
        Returns:
            'auth', 'nginx', or 'unknown'
        """
        # Check for auth.log patterns
        if LogParser.AUTH_LOG_PATTERN.search(log_content):
            if LogParser.FAILED_LOGIN_PATTERN.search(log_content) or LogParser.SUCCESS_LOGIN_PATTERN.search(log_content):
                return 'auth'
        
        # Check for nginx patterns
        if LogParser.NGINX_LOG_PATTERN.search(log_content):
            return 'nginx'
        
        return 'unknown'
