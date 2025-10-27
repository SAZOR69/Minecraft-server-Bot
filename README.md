# Minecraft AFK Bot - 24/7 Server Monitor

A Python bot that keeps your Minecraft Java Edition server online 24/7 by maintaining an active connection and automatically reconnecting if disconnected.

## Features

- ✅ **24/7 Uptime**: Keeps a player connected to prevent server shutdowns due to inactivity
- ✅ **Auto-Reconnect**: Automatically reconnects if the connection is lost
- ✅ **Server Monitoring**: Continuously monitors server status
- ✅ **Human-Like Behavior**: Natural movements and chat messages to avoid bot detection
  - Natural walking, sprinting, sneaking, jumping
  - Random head movements (looking around)
  - Periodic chat messages with customizable text
- ✅ **Chat Logging**: Displays in-game chat messages in the console
- ✅ **Auto-Respawn**: Automatically respawns if the bot dies
- ✅ **Configurable**: Easy YAML configuration file
- ✅ **Multi-Version Support**: Works with Minecraft 1.8 to 1.21+
- ✅ **Offline & Online Mode**: Supports both cracked and premium servers

## Requirements

- Python 3.11 or higher
- Node.js (automatically installed with the `javascript` package)
- Minecraft Java Edition Server

## Installation

1. **Install Dependencies**:
   ```bash
   pip install javascript pyyaml colorama
   ```

2. **Configure the Bot**:
   Edit `config.yaml` with your server details:
   ```yaml
   server:
     host: "your-server-ip"  # Change to your server IP
     port: 25565             # Your server port
     version: "1.20.1"       # Your Minecraft version
   
   bot:
     username: "AFK_Bot"     # Bot's in-game name
     auth: "offline"         # Use "microsoft" for online mode
   ```

3. **Run the Bot**:
   ```bash
   python minecraft_bot.py
   ```

## Configuration Guide

### Server Settings
```yaml
server:
  host: "localhost"          # Server IP or domain
  port: 25565               # Server port (default: 25565)
  version: "1.20.1"         # Minecraft version
```

### Bot Authentication
```yaml
bot:
  username: "AFK_Bot"       # Bot's username
  auth: "offline"           # Options: "offline", "microsoft", "mojang"
```

**Authentication Types**:
- `offline`: For cracked/offline mode servers (no authentication)
- `microsoft`: For online mode servers (requires Microsoft account)
- `mojang`: For legacy Mojang accounts

### Behavior Settings
```yaml
behavior:
  auto_reconnect: true           # Auto-reconnect on disconnect
  reconnect_delay: 5             # Seconds between reconnection attempts
  max_reconnect_attempts: 0      # 0 = unlimited attempts
  
  movement_enabled: false        # Enable random movements
  movement_interval: 30          # Seconds between movements
```

### Logging
```yaml
logging:
  console_output: true          # Show logs in console
  log_file: "bot.log"          # Save logs to file
  log_level: "INFO"            # DEBUG, INFO, WARNING, ERROR
  show_chat: true              # Display chat messages
```

## Usage Examples

### Basic Usage (Offline Server)
```yaml
server:
  host: "localhost"
  port: 25565
  version: "1.20.1"

bot:
  username: "AFK_Bot"
  auth: "offline"
```

### Online Server with Microsoft Account
```yaml
server:
  host: "play.myserver.com"
  port: 25565
  version: "1.20.1"

bot:
  username: "MyAccount"
  auth: "microsoft"
```

### With Human-Like Behavior (to avoid bot detection)
```yaml
behavior:
  # Natural Movement
  movement_enabled: true
  movement_interval: 15
  natural_movement: true
  look_around: true
  
  # Auto Chat Messages
  auto_chat_enabled: true
  chat_interval_min: 60      # Min seconds between messages
  chat_interval_max: 180     # Max seconds between messages
  chat_messages:
    - "Nice day!"
    - "How's everyone doing?"
    - "Anyone need help?"
    - "Great server"
```

## Running on Your Computer

### Windows
1. Open Command Prompt or PowerShell
2. Navigate to the bot directory:
   ```cmd
   cd path\to\minecraft-afk-bot
   ```
3. Run the bot:
   ```cmd
   python minecraft_bot.py
   ```

### Linux/Mac
1. Open Terminal
2. Navigate to the bot directory:
   ```bash
   cd /path/to/minecraft-afk-bot
   ```
3. Run the bot:
   ```bash
   python3 minecraft_bot.py
   ```

### Keep Bot Running in Background

#### Linux/Mac (using screen)
```bash
screen -S minecraft-bot
python3 minecraft_bot.py
# Press Ctrl+A then D to detach
# Reattach with: screen -r minecraft-bot
```

#### Windows (using PowerShell)
```powershell
Start-Process python -ArgumentList "minecraft_bot.py" -WindowStyle Hidden
```

## Troubleshooting

### Connection Issues
- **Problem**: Bot can't connect to server
- **Solution**: Check that:
  - Server IP and port are correct
  - Server is running and accessible
  - Firewall allows the connection
  - Minecraft version matches your server

### Authentication Errors
- **Problem**: "Failed to authenticate" or "Invalid session"
- **Solution**: 
  - For offline servers: Use `auth: "offline"`
  - For online servers: Use `auth: "microsoft"` and ensure you have a valid account

### Bot Gets Kicked
- **Problem**: Server kicks the bot for being AFK
- **Solution**: Enable movement in config:
  ```yaml
  behavior:
    movement_enabled: true
    movement_interval: 30
  ```

### Module Not Found
- **Problem**: `ModuleNotFoundError: No module named 'javascript'`
- **Solution**: Install dependencies:
  ```bash
  pip install javascript pyyaml colorama
  ```

## Features Explained

### Human-Like Behavior (Anti-Detection)
The bot mimics real player behavior to avoid detection:
- **Natural Movement**: Walks, sprints, sneaks, jumps with varying durations
- **Looking Around**: Randomly changes camera view like a real player
- **Auto Chat**: Sends periodic messages from your custom list
- **Random Timing**: All actions use random intervals to appear natural

### Auto-Reconnect
The bot automatically reconnects if it gets disconnected, with configurable delays and retry limits.

### Server Monitoring
Monitors server health and connection status, logging all events to console and/or file.

### Chat Integration
Displays in-game chat in the console with colored output for easy reading.

### Death Handling
If the bot dies in-game, it automatically respawns to maintain the connection.

## Advanced Configuration

### Disable Error Details
```yaml
advanced:
  hide_errors: true
```

### Custom Connect Message
```yaml
advanced:
  chat_on_connect: true
  connect_message: "Monitoring server status"
```

## Logs

The bot creates a `bot.log` file (if configured) with detailed information about:
- Connection events
- Chat messages
- Errors and warnings
- Reconnection attempts

## Safety Notes

- This bot is intended for your own Minecraft servers
- Some servers may not allow bots - check server rules first
- Use responsibly and respect server policies
- Don't use this to bypass player limits unfairly

## Support

If you encounter issues:
1. Check the `bot.log` file for error details
2. Verify your `config.yaml` settings
3. Ensure your server is accessible
4. Check that you're using the correct Minecraft version

## License

This project is open source and free to use for personal purposes.

---

**Note**: This bot runs on your local computer. Keep your computer running for 24/7 uptime, or consider running it on a VPS/dedicated server.
