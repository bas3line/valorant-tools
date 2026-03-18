# Valorant Anti-AFK Tool

A simple script to prevent being kicked from Valorant due to inactivity.

## Features

- Simulates random mouse movements
- Simulates small camera/view changes
- Configurable intervals
- Stealth mode (small movements to avoid detection)

## Requirements

```bash
pip install pyautogui keyboard
```

## Usage

```bash
# Run with default settings (60 second interval, 50px movement)
python valorant_antiafk.py

# Custom interval (in seconds)
python valorant_antiafk.py --interval 30

# Custom movement distance
python valorant_antiafk.py --distance 100

# Stealth mode (smaller, more natural movements)
python valorant_antiafk.py --stealth
```

## Controls

- Press `ESC` to stop the script
- The script will print status updates to the console

## Notes

- This tool is for educational purposes
- Use at your own risk - Valve/Riot may detect unusual input patterns
- Works on Windows, macOS, and Linux
