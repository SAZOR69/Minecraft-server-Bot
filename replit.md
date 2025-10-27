# Minecraft AFK Bot Project

## Overview
A Python-based bot that maintains a 24/7 connection to Minecraft Java Edition servers. The bot prevents server shutdowns due to inactivity by keeping a player connected, automatically reconnecting on disconnects, and monitoring server health.

## Project Structure
```
.
├── minecraft_bot.py    # Main bot application
├── config.yaml         # Configuration file for server and bot settings
├── README.md          # User documentation
├── .gitignore         # Git ignore rules
├── pyproject.toml     # Python dependencies (managed by uv)
└── replit.md          # Project documentation
```

## Technology Stack
- **Language**: Python 3.11
- **Package Manager**: uv
- **Key Libraries**:
  - `javascript`: Bridge to use Mineflayer (Node.js Minecraft bot library)
  - `pyyaml`: Configuration file parsing
  - `colorama`: Colored console output
  - Mineflayer (Node.js): Minecraft protocol implementation

## Features Implemented
1. **AFK Connection**: Maintains active connection to prevent server inactivity shutdowns
2. **Auto-Reconnect**: Automatically reconnects with configurable delays and retry limits
3. **Human-Like Behavior** (Enhanced):
   - Natural movement patterns (walk, sprint, sneak, jump)
   - Random head movements (looking around)
   - Periodic chat messages with customizable text
   - Random timing for all actions
4. **Server Monitoring**: Tracks connection status and server health
5. **Chat Logging**: Displays and logs in-game chat messages
6. **Death Handling**: Auto-respawn on death
7. **Multi-Version Support**: Works with Minecraft 1.8 to 1.21+
8. **Authentication**: Supports offline, Microsoft, and Mojang authentication

## Configuration
The bot is configured via `config.yaml`:
- Server connection details (host, port, version)
- Bot credentials (username, auth type)
- Behavior settings (reconnect, movement, monitoring)
- Logging preferences

## Usage
This bot is designed to run on the user's local computer (not on Replit). Users should:
1. Configure `config.yaml` with their server details
2. Run `python minecraft_bot.py`
3. Keep their computer running for 24/7 operation

## Recent Changes (2025-10-27)
- Initial project setup
- Implemented core bot functionality with mineflayer integration
- Fixed critical issues:
  - Converted recursive reconnection to iterative loop (prevents stack overflow)
  - Added auto-reconnect trigger on all error conditions
  - Implemented server health monitoring loop
  - Removed unused config options for doc/code alignment
- **Enhanced with Human-Like Behavior**:
  - Natural movement system (walk, sprint, sneak, jump, look around)
  - Auto-chat system with customizable messages and random intervals
  - Randomized timing for all actions to avoid detection patterns
- Created configuration system with YAML
- Added comprehensive documentation (README, QUICKSTART)
- Set up Python + Node.js environment with required dependencies
- Tested and verified 24/7 reconnection capability

## Architecture Notes
- Uses JavaScript bridge to leverage Mineflayer library (most mature Minecraft bot framework)
- Event-driven architecture with handlers for login, spawn, chat, errors, kicks, and death
- Iterative reconnection loop prevents stack overflow during extended outages
- Threaded server monitoring system for non-blocking health checks
- Threaded movement system for non-blocking AFK prevention
- YAML-based configuration for user-friendly setup

## Development Notes
- LSP shows 6 type warnings for dynamic bot properties (self.bot.health, etc.) - these are runtime properties and don't affect functionality
- Bot uses Node.js Mineflayer under the hood via the javascript Python package
- Designed for local deployment on user's computer, not cloud hosting
- Workflow on Replit is for demonstration only (no actual Minecraft server to connect to)

## User Guidance
This bot is intended to run on the user's local computer to keep their Minecraft server online 24/7. The user should:
1. Download the project files
2. Install dependencies: `pip install javascript pyyaml colorama`
3. Configure `config.yaml` with their server details
4. Run `python minecraft_bot.py` on their computer
5. Keep their computer running for continuous operation
