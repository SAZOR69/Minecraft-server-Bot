#!/usr/bin/env python3
"""
Minecraft AFK Bot - Keep your Minecraft server online 24/7
Maintains an active connection and monitors server status
"""

import time
import yaml
import logging
import random
import sys
from datetime import datetime
from colorama import Fore, Style, init
from javascript import require, On, Once, AsyncTask, once, off

init(autoreset=True)

class MinecraftAFKBot:
    def __init__(self, config_file='config.yaml'):
        self.config = self.load_config(config_file)
        self.bot = None
        self.mineflayer = None
        self.is_running = False
        self.reconnect_attempts = 0
        self.last_health_check = time.time()
        self.setup_logging()
        
    def load_config(self, config_file):
        """Load configuration from YAML file"""
        try:
            with open(config_file, 'r') as f:
                config = yaml.safe_load(f)
                return config
        except FileNotFoundError:
            print(f"{Fore.RED}Error: {config_file} not found!{Style.RESET_ALL}")
            sys.exit(1)
        except yaml.YAMLError as e:
            print(f"{Fore.RED}Error parsing config file: {e}{Style.RESET_ALL}")
            sys.exit(1)
    
    def setup_logging(self):
        """Configure logging based on config settings"""
        log_config = self.config.get('logging', {})
        log_level = getattr(logging, log_config.get('log_level', 'INFO'))
        
        handlers = []
        
        if log_config.get('console_output', True):
            console_handler = logging.StreamHandler()
            console_handler.setFormatter(
                logging.Formatter('%(asctime)s [%(levelname)s] %(message)s',
                                datefmt='%Y-%m-%d %H:%M:%S')
            )
            handlers.append(console_handler)
        
        if log_config.get('log_file'):
            file_handler = logging.FileHandler(log_config['log_file'])
            file_handler.setFormatter(
                logging.Formatter('%(asctime)s [%(levelname)s] %(message)s',
                                datefmt='%Y-%m-%d %H:%M:%S')
            )
            handlers.append(file_handler)
        
        logging.basicConfig(
            level=log_level,
            handlers=handlers
        )
        self.logger = logging.getLogger(__name__)
    
    def create_bot(self):
        """Create and configure the Minecraft bot"""
        try:
            self.logger.info(f"{Fore.CYAN}Initializing Minecraft bot...{Style.RESET_ALL}")
            
            self.mineflayer = require('mineflayer')
            
            server_config = self.config['server']
            bot_config = self.config['bot']
            
            bot_options = {
                'host': server_config['host'],
                'port': server_config.get('port', 25565),
                'username': bot_config['username'],
                'version': server_config.get('version', False),
            }
            
            auth_type = bot_config.get('auth', 'offline')
            if auth_type == 'microsoft':
                bot_options['auth'] = 'microsoft'
            elif auth_type == 'mojang':
                bot_options['auth'] = 'mojang'
            else:
                bot_options['auth'] = 'offline'
            
            self.bot = self.mineflayer.createBot(bot_options)
            self.setup_event_handlers()
            
            self.logger.info(f"{Fore.GREEN}Bot created successfully{Style.RESET_ALL}")
            return True
            
        except Exception as e:
            self.logger.error(f"{Fore.RED}Failed to create bot: {e}{Style.RESET_ALL}")
            if not self.config['advanced'].get('hide_errors', False):
                self.logger.exception(e)
            return False
    
    def setup_event_handlers(self):
        """Setup all event handlers for the bot"""
        
        @On(self.bot, 'login')
        def handle_login(this):
            try:
                bot_socket = self.bot.player if hasattr(self.bot, 'player') else None
                self.logger.info(f"{Fore.GREEN}✓ Bot logged in as: {self.bot.username}{Style.RESET_ALL}")
                self.is_running = True
                self.reconnect_attempts = 0
            except Exception as e:
                self.logger.error(f"Login handler error: {e}")
        
        @On(self.bot, 'spawn')
        def handle_spawn(this):
            try:
                self.logger.info(f"{Fore.GREEN}✓ Bot spawned in the world{Style.RESET_ALL}")
                
                if self.config['advanced'].get('chat_on_connect', False):
                    message = self.config['advanced'].get('connect_message', 'Bot online')
                    time.sleep(1)
                    try:
                        self.bot.chat(message)
                    except:
                        pass
                
                if self.config['behavior'].get('movement_enabled', False):
                    self.start_movement_loop()
                
                if self.config['behavior'].get('auto_chat_enabled', False):
                    self.start_chat_loop()
                
                self.start_server_monitoring()
                    
            except Exception as e:
                self.logger.error(f"Spawn handler error: {e}")
        
        @On(self.bot, 'chat')
        def handle_chat(this, username, message, *args):
            try:
                if self.config['logging'].get('show_chat', True):
                    if username != self.bot.username:
                        self.logger.info(f"{Fore.YELLOW}[CHAT] <{username}> {message}{Style.RESET_ALL}")
            except Exception as e:
                self.logger.error(f"Chat handler error: {e}")
        
        @On(self.bot, 'error')
        def handle_error(this, err):
            try:
                error_msg = str(err)
                self.logger.error(f"{Fore.RED}Bot error: {error_msg}{Style.RESET_ALL}")
                self.is_running = False
            except Exception as e:
                self.logger.error(f"Error handler error: {e}")
        
        @On(self.bot, 'end')
        def handle_end(this, reason):
            try:
                self.logger.warning(f"{Fore.YELLOW}Bot disconnected. Reason: {reason}{Style.RESET_ALL}")
                self.is_running = False
            except Exception as e:
                self.logger.error(f"End handler error: {e}")
        
        @On(self.bot, 'kicked')
        def handle_kicked(this, reason, loggedIn):
            try:
                self.logger.warning(f"{Fore.RED}Bot was kicked! Reason: {reason}{Style.RESET_ALL}")
                self.is_running = False
            except Exception as e:
                self.logger.error(f"Kick handler error: {e}")
        
        @On(self.bot, 'death')
        def handle_death(this):
            try:
                self.logger.warning(f"{Fore.RED}Bot died! Respawning...{Style.RESET_ALL}")
                try:
                    self.bot.respawn()
                except:
                    pass
            except Exception as e:
                self.logger.error(f"Death handler error: {e}")
        
        @On(self.bot, 'health')
        def handle_health(this):
            try:
                if hasattr(self.bot, 'health') and self.bot.health <= 0:
                    self.logger.warning(f"{Fore.YELLOW}Low health detected{Style.RESET_ALL}")
            except Exception as e:
                pass
    
    def start_movement_loop(self):
        """Start natural movement to appear human-like"""
        def move_naturally():
            while self.is_running and self.config['behavior'].get('movement_enabled', False):
                try:
                    if not self.bot or not hasattr(self.bot, 'setControlState'):
                        time.sleep(1)
                        continue
                    
                    interval = self.config['behavior'].get('movement_interval', 15)
                    natural = self.config['behavior'].get('natural_movement', True)
                    look_around = self.config['behavior'].get('look_around', True)
                    
                    if natural:
                        action = random.choice([
                            'walk_forward', 'walk_back', 'walk_left', 'walk_right',
                            'walk_forward_long', 'sprint', 'sneak', 'jump', 'look', 'stand'
                        ])
                        
                        if action == 'walk_forward':
                            self.bot.setControlState('forward', True)
                            time.sleep(random.uniform(1.0, 3.0))
                            self.bot.setControlState('forward', False)
                            
                        elif action == 'walk_forward_long':
                            self.bot.setControlState('forward', True)
                            time.sleep(random.uniform(3.0, 6.0))
                            self.bot.setControlState('forward', False)
                            
                        elif action == 'walk_back':
                            self.bot.setControlState('back', True)
                            time.sleep(random.uniform(0.5, 1.5))
                            self.bot.setControlState('back', False)
                            
                        elif action in ['walk_left', 'walk_right']:
                            direction = 'left' if action == 'walk_left' else 'right'
                            self.bot.setControlState(direction, True)
                            time.sleep(random.uniform(0.5, 2.0))
                            self.bot.setControlState(direction, False)
                            
                        elif action == 'sprint':
                            self.bot.setControlState('sprint', True)
                            self.bot.setControlState('forward', True)
                            time.sleep(random.uniform(2.0, 4.0))
                            self.bot.setControlState('forward', False)
                            self.bot.setControlState('sprint', False)
                            
                        elif action == 'sneak':
                            self.bot.setControlState('sneak', True)
                            self.bot.setControlState('forward', True)
                            time.sleep(random.uniform(1.0, 2.0))
                            self.bot.setControlState('forward', False)
                            self.bot.setControlState('sneak', False)
                            
                        elif action == 'jump':
                            self.bot.setControlState('jump', True)
                            time.sleep(0.3)
                            self.bot.setControlState('jump', False)
                            
                        elif action == 'look' and look_around:
                            try:
                                yaw = random.uniform(-3.14, 3.14)
                                pitch = random.uniform(-1.5, 1.5)
                                self.bot.look(yaw, pitch, True)
                            except:
                                pass
                                
                        elif action == 'stand':
                            time.sleep(random.uniform(2.0, 5.0))
                    
                    else:
                        movements = ['forward', 'back', 'left', 'right', 'jump']
                        movement = random.choice(movements)
                        self.bot.setControlState(movement, True)
                        time.sleep(0.5)
                        self.bot.setControlState(movement, False)
                    
                    time.sleep(interval)
                    
                except Exception as e:
                    self.logger.debug(f"Movement error: {e}")
                    time.sleep(5)
        
        import threading
        movement_thread = threading.Thread(target=move_naturally, daemon=True)
        movement_thread.start()
        self.logger.info(f"{Fore.CYAN}Natural movement system started{Style.RESET_ALL}")
    
    def start_chat_loop(self):
        """Send periodic chat messages to appear human-like"""
        def send_chat_messages():
            chat_messages = self.config['behavior'].get('chat_messages', [])
            if not chat_messages:
                self.logger.warning("Auto-chat enabled but no messages configured")
                return
            
            min_interval = self.config['behavior'].get('chat_interval_min', 60)
            max_interval = self.config['behavior'].get('chat_interval_max', 180)
            
            time.sleep(random.uniform(min_interval, max_interval))
            
            while self.is_running and self.config['behavior'].get('auto_chat_enabled', False):
                try:
                    if self.bot and hasattr(self.bot, 'chat'):
                        message = random.choice(chat_messages)
                        self.bot.chat(message)
                        self.logger.info(f"{Fore.GREEN}[BOT CHAT] Sent: {message}{Style.RESET_ALL}")
                        
                        interval = random.uniform(min_interval, max_interval)
                        time.sleep(interval)
                    else:
                        time.sleep(5)
                except Exception as e:
                    self.logger.debug(f"Chat error: {e}")
                    time.sleep(10)
        
        import threading
        chat_thread = threading.Thread(target=send_chat_messages, daemon=True)
        chat_thread.start()
        self.logger.info(f"{Fore.CYAN}Auto-chat system started{Style.RESET_ALL}")
    
    def start_server_monitoring(self):
        """Start server health monitoring loop"""
        def monitor_server():
            check_interval = self.config['behavior'].get('health_check_interval', 60)
            while self.is_running:
                try:
                    time.sleep(check_interval)
                    if self.is_running and self.bot:
                        if hasattr(self.bot, 'player') and self.bot.player:
                            self.logger.debug(f"{Fore.GREEN}[Monitor] Connection healthy{Style.RESET_ALL}")
                        else:
                            self.logger.debug(f"{Fore.YELLOW}[Monitor] Checking connection status{Style.RESET_ALL}")
                except Exception as e:
                    self.logger.debug(f"Monitoring error: {e}")
                    break
        
        import threading
        monitor_thread = threading.Thread(target=monitor_server, daemon=True)
        monitor_thread.start()
    
    def handle_reconnect(self):
        """Handle reconnection logic with iterative retries"""
        if not self.config['behavior'].get('auto_reconnect', True):
            self.logger.info("Auto-reconnect disabled. Bot stopped.")
            return False
        
        max_attempts = self.config['behavior'].get('max_reconnect_attempts', 0)
        delay = self.config['behavior'].get('reconnect_delay', 5)
        
        while True:
            if max_attempts > 0 and self.reconnect_attempts >= max_attempts:
                self.logger.error(f"{Fore.RED}Max reconnection attempts reached. Stopping bot.{Style.RESET_ALL}")
                return False
            
            self.reconnect_attempts += 1
            
            self.logger.info(f"{Fore.CYAN}Attempting to reconnect in {delay} seconds... (Attempt {self.reconnect_attempts}){Style.RESET_ALL}")
            time.sleep(delay)
            
            if self.create_bot():
                self.is_running = True
                return True
    
    def start(self):
        """Start the bot"""
        self.logger.info(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        self.logger.info(f"{Fore.CYAN}  Minecraft AFK Bot - Server Monitor{Style.RESET_ALL}")
        self.logger.info(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        
        server_config = self.config['server']
        self.logger.info(f"{Fore.WHITE}Server: {server_config['host']}:{server_config.get('port', 25565)}{Style.RESET_ALL}")
        self.logger.info(f"{Fore.WHITE}Username: {self.config['bot']['username']}{Style.RESET_ALL}")
        self.logger.info(f"{Fore.WHITE}Version: {server_config.get('version', 'auto')}{Style.RESET_ALL}")
        self.logger.info(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        
        if not self.create_bot():
            self.logger.error("Failed to start bot. Check your configuration.")
            return
        
        self.logger.info(f"{Fore.GREEN}Bot is now running. Press Ctrl+C to stop.{Style.RESET_ALL}")
        
        try:
            while True:
                time.sleep(1)
                
                if not self.is_running:
                    self.logger.debug("Bot is no longer running, checking reconnect...")
                    if self.config['behavior'].get('auto_reconnect', True):
                        if self.handle_reconnect():
                            self.logger.info(f"{Fore.GREEN}Reconnected! Continuing operation...{Style.RESET_ALL}")
                            continue
                        else:
                            self.logger.error("Reconnection failed. Stopping bot.")
                            break
                    else:
                        break
                    
        except KeyboardInterrupt:
            self.logger.info(f"\n{Fore.YELLOW}Shutting down bot...{Style.RESET_ALL}")
            self.stop()
            return
    
    def stop(self):
        """Stop the bot gracefully"""
        try:
            if self.bot:
                self.is_running = False
                try:
                    self.bot.quit()
                except:
                    pass
            self.logger.info(f"{Fore.GREEN}Bot stopped successfully.{Style.RESET_ALL}")
        except Exception as e:
            self.logger.error(f"Error stopping bot: {e}")

def main():
    """Main entry point"""
    print(f"{Fore.CYAN}Starting Minecraft AFK Bot...{Style.RESET_ALL}")
    
    try:
        bot = MinecraftAFKBot('config.yaml')
        bot.start()
    except Exception as e:
        print(f"{Fore.RED}Fatal error: {e}{Style.RESET_ALL}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()
