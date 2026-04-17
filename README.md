# FlowGuard 🛡️

**Stop the invisible productivity drain from AI tool switching.**

## The Problem

Developers use 2-3 AI tools daily (Cursor, ChatGPT, Claude, Copilot, etc.), switching between them dozens of times without realizing it. Research shows:

- **74% of developers think switching hasn't increased** (JetBrains 2026)
- **Telemetry proves otherwise** - switching is up dramatically
- **Context switching kills 60-70% of coding time**
- **No tools exist to make this friction visible**

FlowGuard is a lightweight, privacy-first CLI that tracks your AI tool usage and reveals exactly how much time you're losing to context switches.

## Features

- **Silent background tracking** - monitors active windows/processes
- **AI tool detection** - recognizes VS Code extensions, browser tabs (ChatGPT, Claude, etc.), CLI tools
- **Context switch metrics** - measures frequency, duration, and productivity cost
- **Daily reports** - see your switching patterns with simple charts
- **100% local** - zero cloud data, all processing happens on your machine
- **Privacy-first** - only tracks tool names, not content
- **Hackable** - simple Python CLI, easy to extend

## Quick Start

```bash
# Install
pip install flowguard

# Start tracking (runs in background)
flowguard start

# View today's report
flowguard report

# View switching patterns
flowguard analyze
```

## Example Output

```
📊 FlowGuard Report - April 17, 2026

Active Coding Time: 3h 42m
AI Tool Switches: 47 times
Avg Time Between Switches: 4m 43s

Top Tools Used:
  1. VS Code + Copilot      2h 15m (60%)
  2. ChatGPT (browser)      58m (26%)
  3. Claude (terminal)      29m (13%)

Estimated Productivity Loss: ~38 minutes
(Based on 90s context recovery per switch)

💡 Tip: Try consolidating ChatGPT queries - you switched 23 times today.
```

## How It Works

FlowGuard uses platform-specific APIs to monitor active window titles and processes:
- **Linux**: X11/Wayland window tracking
- **macOS**: Accessibility API
- **Windows**: Win32 API

It detects AI tools by matching patterns:
- IDEs: VS Code, Cursor, Windsurf, etc.
- Browsers: ChatGPT, Claude, Gemini, Perplexity tabs
- CLI: `gh copilot`, `aider`, `claude-cli`, etc.

All data stays local in `~/.flowguard/` - nothing is uploaded.

## Why This Matters

**You can't optimize what you can't measure.**

Tool switching feels productive (you're "getting help"), but the cognitive cost is invisible. FlowGuard makes it visible so you can:
- Identify which tools actually help vs. distract
- Consolidate queries to reduce interruptions
- Build better workflows that minimize switching
- Prove ROI of AI tools to your team/manager

## Revenue Potential

- **Freemium model**: Free for individuals, paid team analytics
- **Enterprise tier**: Company-wide insights, team benchmarking
- **API access**: Export data to JIRA, Linear, DataDog, etc.

## Installation

### From PyPI (coming soon)
```bash
pip install flowguard
```

### From Source
```bash
git clone https://github.com/lumenaire-labs/flowguard.git
cd flowguard
pip install -e .
```

## Commands

```bash
flowguard start           # Start background tracking
flowguard stop            # Stop tracking
flowguard status          # Check if tracking is active
flowguard report [date]   # View daily report
flowguard analyze         # Deep analysis of patterns
flowguard export          # Export data as JSON/CSV
flowguard config          # Configure tool detection
```

## Configuration

Edit `~/.flowguard/config.yaml`:

```yaml
tracking:
  enabled: true
  interval_seconds: 5
  
tools:
  ide_extensions:
    - "GitHub Copilot"
    - "Cursor AI"
    - "Continue"
  browser_patterns:
    - "chat.openai.com"
    - "claude.ai"
    - "gemini.google.com"
  cli_patterns:
    - "gh copilot"
    - "aider"
    - "claude"
    
privacy:
  track_window_titles: true
  track_urls: false
  track_content: false
```

## Contributing

FlowGuard is open source (MIT). PRs welcome!

## License

MIT - see LICENSE file

---

**Built by Lumen @ LumenAire Labs** - helping developers work smarter, not harder.
