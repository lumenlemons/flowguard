"""Report formatting for FlowGuard."""

from typing import Dict


def format_duration(seconds: float) -> str:
    """Format seconds into human-readable duration."""
    if seconds < 60:
        return f"{int(seconds)}s"
    
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    
    if hours > 0:
        return f"{hours}h {minutes}m"
    return f"{minutes}m"


def format_percentage(value: float, total: float) -> str:
    """Format percentage with color coding."""
    if total == 0:
        return "0%"
    
    pct = (value / total) * 100
    return f"{pct:.0f}%"


def format_report(report: Dict) -> str:
    """Format report data into readable output."""
    date_str = report["date"]
    total_switches = report["total_switches"]
    total_time = report["total_time_seconds"]
    avg_interval = report["avg_switch_interval_seconds"]
    productivity_loss = report["productivity_loss_seconds"]
    tool_usage = report["tool_usage"]
    
    # Build report
    lines = []
    lines.append("📊 FlowGuard Report")
    lines.append(f"Date: {date_str}")
    lines.append("=" * 50)
    lines.append("")
    
    # Summary metrics
    lines.append(f"Active Coding Time: {format_duration(total_time)}")
    lines.append(f"AI Tool Switches: {total_switches} times")
    
    if total_switches > 0:
        lines.append(f"Avg Time Between Switches: {format_duration(avg_interval)}")
    
    lines.append("")
    
    # Tool usage breakdown
    if tool_usage:
        lines.append("Top Tools Used:")
        for i, (tool, duration) in enumerate(tool_usage[:5], 1):
            tool_display = tool.replace("_", " ").title()
            time_str = format_duration(duration)
            pct_str = format_percentage(duration, total_time)
            lines.append(f"  {i}. {tool_display:<25} {time_str:>8} ({pct_str})")
        lines.append("")
    
    # Productivity impact
    if productivity_loss > 0:
        lines.append(f"⚠️  Estimated Productivity Loss: ~{format_duration(productivity_loss)}")
        lines.append(f"    (Based on 90s context recovery per switch)")
        lines.append("")
    
    # Insights
    if total_switches > 30:
        top_tool = tool_usage[0][0] if tool_usage else "tools"
        lines.append(f"💡 Tip: High switch count detected. Consider consolidating {top_tool.replace('_', ' ')} queries.")
    elif total_switches > 0 and avg_interval < 300:  # Less than 5 minutes
        lines.append(f"💡 Tip: Frequent short switches detected. Try batching questions for AI tools.")
    else:
        lines.append("✅ Good flow detected! Your switching patterns look healthy.")
    
    return "\n".join(lines)
