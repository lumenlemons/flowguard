"""Core tracking logic for FlowGuard."""

import os
import time
import json
from datetime import datetime, date
from pathlib import Path
from typing import Dict, List, Optional
import subprocess


class AIToolTracker:
    """Tracks active AI tools and context switches."""
    
    def __init__(self, data_dir: Optional[Path] = None):
        self.data_dir = data_dir or Path.home() / ".flowguard"
        self.data_dir.mkdir(exist_ok=True)
        
        self.current_tool = None
        self.last_switch_time = None
        self.session_data = []
        
        # AI tool patterns
        self.tool_patterns = {
            "vscode_copilot": ["Visual Studio Code", "copilot"],
            "cursor": ["Cursor"],
            "windsurf": ["Windsurf"],
            "chatgpt": ["chat.openai.com", "ChatGPT"],
            "claude": ["claude.ai", "Claude"],
            "gemini": ["gemini.google.com", "Gemini"],
            "perplexity": ["perplexity.ai", "Perplexity"],
            "github_copilot": ["gh copilot"],
            "aider": ["aider"],
            "continue": ["Continue"],
        }
    
    def get_active_window_linux(self) -> Optional[Dict]:
        """Get active window info on Linux (X11)."""
        try:
            # Try xdotool first
            result = subprocess.run(
                ["xdotool", "getactivewindow", "getwindowname"],
                capture_output=True,
                text=True,
                timeout=1
            )
            if result.returncode == 0:
                window_title = result.stdout.strip()
                
                # Get process info
                pid_result = subprocess.run(
                    ["xdotool", "getactivewindow", "getwindowpid"],
                    capture_output=True,
                    text=True,
                    timeout=1
                )
                
                if pid_result.returncode == 0:
                    pid = pid_result.stdout.strip()
                    proc_result = subprocess.run(
                        ["ps", "-p", pid, "-o", "comm="],
                        capture_output=True,
                        text=True,
                        timeout=1
                    )
                    process_name = proc_result.stdout.strip() if proc_result.returncode == 0 else "unknown"
                    
                    return {
                        "window_title": window_title,
                        "process": process_name,
                        "timestamp": datetime.now().isoformat()
                    }
        except (subprocess.TimeoutExpired, FileNotFoundError):
            pass
        
        return None
    
    def detect_ai_tool(self, window_info: Dict) -> Optional[str]:
        """Detect which AI tool is active based on window info."""
        if not window_info:
            return None
        
        window_text = f"{window_info.get('window_title', '')} {window_info.get('process', '')}".lower()
        
        for tool_name, patterns in self.tool_patterns.items():
            for pattern in patterns:
                if pattern.lower() in window_text:
                    return tool_name
        
        return None
    
    def record_switch(self, tool_name: str, timestamp: datetime):
        """Record a context switch event."""
        duration = 0
        if self.last_switch_time:
            duration = (timestamp - self.last_switch_time).total_seconds()
        
        switch_event = {
            "from_tool": self.current_tool,
            "to_tool": tool_name,
            "timestamp": timestamp.isoformat(),
            "duration_seconds": duration
        }
        
        self.session_data.append(switch_event)
        self.current_tool = tool_name
        self.last_switch_time = timestamp
    
    def save_session_data(self):
        """Save session data to daily log file."""
        today = date.today().isoformat()
        log_file = self.data_dir / f"switches_{today}.jsonl"
        
        with open(log_file, "a") as f:
            for event in self.session_data:
                f.write(json.dumps(event) + "\n")
        
        self.session_data = []
    
    def track_loop(self, interval_seconds: int = 5):
        """Main tracking loop."""
        print(f"🛡️  FlowGuard tracking started (checking every {interval_seconds}s)")
        print(f"📁 Data directory: {self.data_dir}")
        print("Press Ctrl+C to stop\n")
        
        save_counter = 0
        
        try:
            while True:
                window_info = self.get_active_window_linux()
                tool = self.detect_ai_tool(window_info)
                
                if tool and tool != self.current_tool:
                    now = datetime.now()
                    print(f"[{now.strftime('%H:%M:%S')}] Switch: {self.current_tool or 'none'} → {tool}")
                    self.record_switch(tool, now)
                
                # Save every minute
                save_counter += 1
                if save_counter >= (60 // interval_seconds):
                    self.save_session_data()
                    save_counter = 0
                
                time.sleep(interval_seconds)
        
        except KeyboardInterrupt:
            print("\n\n🛑 Stopping FlowGuard...")
            self.save_session_data()
            print("✅ Session data saved")
    
    def load_daily_switches(self, target_date: Optional[date] = None) -> List[Dict]:
        """Load switch data for a specific date."""
        target = target_date or date.today()
        log_file = self.data_dir / f"switches_{target.isoformat()}.jsonl"
        
        if not log_file.exists():
            return []
        
        switches = []
        with open(log_file, "r") as f:
            for line in f:
                switches.append(json.loads(line.strip()))
        
        return switches
    
    def generate_report(self, target_date: Optional[date] = None) -> Dict:
        """Generate daily productivity report."""
        switches = self.load_daily_switches(target_date)
        
        if not switches:
            return {"error": "No data for this date"}
        
        # Calculate metrics
        total_switches = len(switches)
        tool_time = {}
        
        for switch in switches:
            tool = switch["to_tool"]
            duration = switch["duration_seconds"]
            tool_time[tool] = tool_time.get(tool, 0) + duration
        
        total_time = sum(tool_time.values())
        avg_switch_interval = total_time / total_switches if total_switches > 0 else 0
        
        # Estimate productivity loss (90 seconds context recovery per switch)
        productivity_loss_seconds = total_switches * 90
        
        # Sort tools by time
        sorted_tools = sorted(tool_time.items(), key=lambda x: x[1], reverse=True)
        
        return {
            "date": (target_date or date.today()).isoformat(),
            "total_switches": total_switches,
            "total_time_seconds": total_time,
            "avg_switch_interval_seconds": avg_switch_interval,
            "productivity_loss_seconds": productivity_loss_seconds,
            "tool_usage": sorted_tools
        }
