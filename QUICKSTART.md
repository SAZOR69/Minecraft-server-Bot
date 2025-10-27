# Quick Start Guide

## Get Started in 3 Steps

### 1. Install Dependencies

```bash
# Install Python packages
pip install javascript pyyaml colorama

# The javascript package will automatically install Node.js dependencies
```

### 2. Configure Your Server

Edit `config.yaml`:

```yaml
server:
  host: "your-server-ip"  # Change this to your Minecraft server
  port: 25565
  version: "1.20.1"       # Your Minecraft version

bot:
  username: "AFK_Bot"
  auth: "offline"         # Use "microsoft" for online servers
```

### 3. Run the Bot

```bash
python minecraft_bot.py
```

That's it! The bot will:
- Connect to your server
- Stay online 24/7
- Automatically reconnect if disconnected
- Monitor server health continuously

## Common Configurations

### For Cracked/Offline Servers
```yaml
bot:
  auth: "offline"
```

### For Premium/Online Servers
```yaml
bot:
  auth: "microsoft"  # You'll need to authenticate
```

### Enable Human-Like Behavior (Avoid Bot Detection)
```yaml
behavior:
  # Natural Movement
  movement_enabled: true
  movement_interval: 15
  natural_movement: true
  look_around: true
  
  # Auto Chat Messages
  auto_chat_enabled: true
  chat_interval_min: 60
  chat_interval_max: 180
  chat_messages:
    - "Nice day!"
    - "How's everyone doing?"
    - "Anyone need help?"
    - "Great server"
```

## Running in Background

### Windows (PowerShell)
```powershell
Start-Process python -ArgumentList "minecraft_bot.py" -WindowStyle Hidden
```

### Linux/Mac (screen)
```bash
screen -S minecraft-bot
python minecraft_bot.py
# Press Ctrl+A then D to detach
```

## Troubleshooting

**Can't connect?**
- Check server IP and port
- Make sure server is running
- Verify Minecraft version matches

**Bot gets kicked?**
- Enable movement: `movement_enabled: true`
- Check if server allows bots

**Module errors?**
- Run: `pip install javascript pyyaml colorama`

For more details, see [README.md](README.md)
