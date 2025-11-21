#!/usr/bin/env python3
"""
Log Analysis Tool - Main Entry Point
Analyzes log files for suspicious activity including failed logins, 404 errors, 
high-frequency requests, and suspicious user agents.

Usage:
    python analyze_logs.py <log_file> [--output-dir OUTPUT_DIR]
    python analyze_logs.py logs/auth.log
    python analyze_logs.py logs/nginx_access.log --output-dir ./output
"""

import argparse
import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from log_parser import LogParser
from log_analyzer import LogAnalyzer
from report_generator import ReportGenerator, Colors


def validate_log_file(file_path: str) -> Path:
    """
    Validate that the log file exists and is readable.
    
    Args:
        file_path: Path to the log file
        
    Returns:
        Path object if valid
        
    Raises:
        FileNotFoundError: If file doesn't exist or is not readable
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Log file not found: {file_path}")
    if not path.is_file():
        raise FileNotFoundError(f"Path is not a file: {file_path}")
    return path


def analyze_log_file(log_path: Path, output_dir: Path = None) -> None:
    """
    Main analysis function. Orchestrates parsing, analysis, and report generation.
    
    Args:
        log_path: Path to the log file to analyze
        output_dir: Directory to save output reports (default: ./output)
    """
    # Set default output directory
    if output_dir is None:
        output_dir = Path('./output')
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Read log file
    print(f"\n{Colors.BLUE}[*] Reading log file: {log_path}{Colors.RESET}")
    try:
        with open(log_path, 'r') as f:
            log_content = f.read()
    except IOError as e:
        print(f"{Colors.RED}[!] Error reading log file: {e}{Colors.RESET}")
        sys.exit(1)
    
    # Detect log type
    print(f"{Colors.BLUE}[*] Detecting log file type...{Colors.RESET}")
    log_type = LogParser.detect_log_type(log_content)
    
    if log_type == 'unknown':
        print(f"{Colors.RED}[!] Could not detect log file type. Supported formats: auth.log, nginx access.log{Colors.RESET}")
        sys.exit(1)
    
    print(f"{Colors.GREEN}✓ Detected log type: {log_type.upper()}{Colors.RESET}")
    
    # Parse log file
    print(f"{Colors.BLUE}[*] Parsing log file...{Colors.RESET}")
    if log_type == 'auth':
        entries = LogParser.parse_auth_log(log_content)
        analysis_result = LogAnalyzer.analyze_auth_logs(entries)
    else:  # nginx
        entries = LogParser.parse_nginx_log(log_content)
        analysis_result = LogAnalyzer.analyze_nginx_logs(entries)
    
    print(f"{Colors.GREEN}✓ Parsed {len(entries)} log entries{Colors.RESET}")
    
    # Generate terminal report
    print(f"{Colors.BLUE}[*] Generating reports...{Colors.RESET}")
    terminal_report = ReportGenerator.generate_terminal_report(analysis_result)
    
    # Display terminal report
    print(terminal_report)
    
    # Export to JSON
    json_path = output_dir / 'suspicious_activity.json'
    try:
        ReportGenerator.export_to_json(analysis_result, str(json_path))
        print(f"{Colors.GREEN}✓ JSON report saved: {json_path}{Colors.RESET}")
    except IOError as e:
        print(f"{Colors.RED}[!] Error saving JSON report: {e}{Colors.RESET}")
    
    # Export to CSV
    csv_path = output_dir / 'flagged_ips.csv'
    try:
        ReportGenerator.export_to_csv(analysis_result, str(csv_path))
        print(f"{Colors.GREEN}✓ CSV report saved: {csv_path}{Colors.RESET}")
    except IOError as e:
        print(f"{Colors.RED}[!] Error saving CSV report: {e}{Colors.RESET}")
    
    print(f"\n{Colors.CYAN}Analysis complete!{Colors.RESET}\n")


def main():
    """Parse command-line arguments and run analysis."""
    parser = argparse.ArgumentParser(
        description='Analyze log files for suspicious activity',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s logs/auth.log
  %(prog)s logs/nginx_access.log --output-dir ./reports
  %(prog)s /var/log/auth.log --output-dir /tmp/analysis
        """
    )
    
    parser.add_argument(
        'log_file',
        help='Path to the log file to analyze (auth.log or nginx access.log)'
    )
    
    parser.add_argument(
        '--output-dir',
        default='./output',
        help='Directory to save analysis reports (default: ./output)'
    )
    
    parser.add_argument(
        '--no-color',
        action='store_true',
        help='Disable colored terminal output'
    )
    
    args = parser.parse_args()
    
    # Disable colors if requested
    if args.no_color:
        Colors.disable()
    
    # Validate log file
    try:
        log_path = validate_log_file(args.log_file)
    except FileNotFoundError as e:
        print(f"{Colors.RED}[!] {e}{Colors.RESET}", file=sys.stderr)
        sys.exit(1)
    
    # Run analysis
    try:
        analyze_log_file(log_path, Path(args.output_dir))
    except Exception as e:
        print(f"{Colors.RED}[!] Unexpected error: {e}{Colors.RESET}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
