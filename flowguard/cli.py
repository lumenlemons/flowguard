"""Command-line interface for FlowGuard."""

import sys
from datetime import date, datetime
from pathlib import Path
import argparse

from .tracker import AIToolTracker
from .report import format_report


def format_duration(seconds: float) -> str:
    """Format seconds into human-readable duration."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    
    if hours > 0:
        return f"{hours}h {minutes}m"
    return f"{minutes}m"


def cmd_start(args):
    """Start tracking AI tool switches."""
    tracker = AIToolTracker()
    
    try:
        tracker.track_loop(interval_seconds=args.interval)
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


def cmd_report(args):
    """Generate and display daily report."""
    tracker = AIToolTracker()
    
    target_date = None
    if args.date:
        try:
            target_date = datetime.strptime(args.date, "%Y-%m-%d").date()
        except ValueError:
            print(f"❌ Invalid date format. Use YYYY-MM-DD", file=sys.stderr)
            sys.exit(1)
    
    report = tracker.generate_report(target_date)
    
    if "error" in report:
        print(f"❌ {report['error']}")
        sys.exit(1)
    
    print(format_report(report))


def cmd_analyze(args):
    """Analyze switching patterns over multiple days."""
    tracker = AIToolTracker()
    
    print("📊 FlowGuard Analysis (Last 7 Days)\n")
    print("Coming soon! For now, use: flowguard report")
    
    # TODO: Implement multi-day analysis


def cmd_export(args):
    """Export data to JSON/CSV."""
    print("📦 Export functionality coming soon!")
    print(f"   Data location: ~/.flowguard/")


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="FlowGuard - Track AI tool context switching",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  flowguard start                 # Start tracking
  flowguard report                # View today's report
  flowguard report 2026-04-16     # View specific date
  flowguard analyze               # Analyze patterns
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # Start command
    start_parser = subparsers.add_parser("start", help="Start tracking AI tool switches")
    start_parser.add_argument(
        "--interval", 
        type=int, 
        default=5,
        help="Check interval in seconds (default: 5)"
    )
    start_parser.set_defaults(func=cmd_start)
    
    # Report command
    report_parser = subparsers.add_parser("report", help="Generate daily report")
    report_parser.add_argument(
        "date",
        nargs="?",
        help="Date in YYYY-MM-DD format (default: today)"
    )
    report_parser.set_defaults(func=cmd_report)
    
    # Analyze command
    analyze_parser = subparsers.add_parser("analyze", help="Analyze switching patterns")
    analyze_parser.set_defaults(func=cmd_analyze)
    
    # Export command
    export_parser = subparsers.add_parser("export", help="Export data")
    export_parser.add_argument(
        "--format",
        choices=["json", "csv"],
        default="json",
        help="Export format"
    )
    export_parser.set_defaults(func=cmd_export)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    args.func(args)


if __name__ == "__main__":
    main()
