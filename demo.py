#!/usr/bin/env python3
"""Demo script to generate synthetic FlowGuard data."""

import json
from datetime import datetime, timedelta, date
from pathlib import Path
import random


def generate_demo_data(num_switches=50):
    """Generate realistic switching data for today."""
    data_dir = Path.home() / ".flowguard"
    data_dir.mkdir(exist_ok=True)
    
    today = date.today().isoformat()
    log_file = data_dir / f"switches_{today}.jsonl"
    
    tools = [
        "vscode_copilot",
        "chatgpt",
        "claude",
        "cursor",
        "github_copilot"
    ]
    
    # Start 4 hours ago
    current_time = datetime.now() - timedelta(hours=4)
    current_tool = random.choice(tools)
    
    switches = []
    
    for i in range(num_switches):
        # Random interval between switches (2-15 minutes)
        duration = random.randint(120, 900)
        current_time += timedelta(seconds=duration)
        
        # Pick a different tool
        next_tool = random.choice([t for t in tools if t != current_tool])
        
        switch = {
            "from_tool": current_tool,
            "to_tool": next_tool,
            "timestamp": current_time.isoformat(),
            "duration_seconds": duration
        }
        
        switches.append(switch)
        current_tool = next_tool
    
    # Write to file
    with open(log_file, "w") as f:
        for switch in switches:
            f.write(json.dumps(switch) + "\n")
    
    print(f"✅ Generated {num_switches} synthetic switches")
    print(f"📁 Saved to: {log_file}")
    print(f"\nNow run: flowguard report")


if __name__ == "__main__":
    generate_demo_data()
