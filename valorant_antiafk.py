#!/usr/bin/env python3
"""
Valorant Anti-AFK Tool
Prevents being kicked from Valorant for inactivity
"""

import time
import random
import argparse
import sys
import os

try:
    import pyautogui
    import keyboard
except ImportError:
    print("Required packages not installed. Run: pip install pyautogui keyboard")
    sys.exit(1)

# Safety settings
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.1


class ValorantAntiAFK:
    def __init__(self, interval=60, distance=50, stealth=False):
        self.interval = interval
        self.distance = distance
        self.stealth = stealth
        self.running = True
        
        if stealth:
            self.distance = random.randint(10, 30)
            self.interval = random.randint(45, 90)
    
    def get_random_position(self):
        """Get current mouse position and add small offset"""
        x, y = pyautogui.position()
        
        # Random direction
        dx = random.choice([-1, 1]) * random.randint(10, self.distance)
        dy = random.choice([-1, 1]) * random.randint(10, self.distance)
        
        # Keep within screen bounds
        screen_width, screen_height = pyautogui.size()
        new_x = max(0, min(screen_width - 1, x + dx))
        new_y = max(0, min(screen_height - 1, y + dy))
        
        return new_x, new_y
    
    def move_mouse(self):
        """Move mouse to random position"""
        new_x, new_y = self.get_random_position()
        
        if self.stealth:
            # More natural, slower movement for stealth
            pyautogui.moveTo(new_x, new_y, duration=random.uniform(0.5, 1.5))
        else:
            # Quick movement
            pyautogui.moveTo(new_x, new_y, duration=random.uniform(0.2, 0.5))
        
        # Small camera movement (optional)
        try:
            # Move mouse back slightly for view shift
            pyautogui.move(random.randint(-20, 20), random.randint(-20, 20))
        except:
            pass
    
    def press_key(self):
        """Randomly press a key"""
        keys = ['w', 'a', 's', 'd', 'space']
        key = random.choice(keys)
        
        if self.stealth:
            # Very short keypress
            keyboard.press(key)
            time.sleep(random.uniform(0.05, 0.1))
            keyboard.release(key)
        else:
            keyboard.press(key)
            time.sleep(random.uniform(0.1, 0.2))
            keyboard.release(key)
    
    def stop(self):
        """Stop the anti-AFK tool"""
        self.running = False
        print("\n[!] Anti-AFK stopped")
    
    def run(self):
        """Main loop"""
        print("=" * 50)
        print("  Valorant Anti-AFK Tool")
        print("=" * 50)
        print(f"Interval: {self.interval} seconds")
        print(f"Movement distance: {self.distance}px")
        print(f"Stealth mode: {'Enabled' if self.stealth else 'Disabled'}")
        print("-" * 50)
        print("Press ESC to stop")
        print("-" * 50)
        
        # Setup ESC to stop
        keyboard.add_hotkey('esc', self.stop)
        
        while self.running:
            try:
                # Randomize interval slightly
                actual_interval = self.interval + random.randint(-10, 10)
                if actual_interval < 10:
                    actual_interval = 10
                
                print(f"[*] Moving mouse in {actual_interval}s...")
                time.sleep(actual_interval)
                
                if not self.running:
                    break
                
                # Mouse movement
                self.move_mouse()
                print("[*] Mouse moved")
                
                # Random keypress (50% chance)
                if random.random() > 0.5:
                    self.press_key()
                    print("[*] Key pressed")
                
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"[!] Error: {e}")
                time.sleep(5)
        
        keyboard.remove_all_hotkeys()


def main():
    parser = argparse.ArgumentParser(description='Valorant Anti-AFK Tool')
    parser.add_argument('--interval', type=int, default=60,
                        help='Interval between movements in seconds (default: 60)')
    parser.add_argument('--distance', type=int, default=50,
                        help='Distance to move mouse in pixels (default: 50)')
    parser.add_argument('--stealth', action='store_true',
                        help='Enable stealth mode (smaller movements)')
    
    args = parser.parse_args()
    
    antiafk = ValorantAntiAFK(
        interval=args.interval,
        distance=args.distance,
        stealth=args.stealth
    )
    
    antiafk.run()


if __name__ == '__main__':
    main()
