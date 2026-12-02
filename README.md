# Odeon musicplayer
Browse and play your favorite songs easily within the terminal. Vim-style navigation makes it familiar to terminal users.

![Static Badge](https://img.shields.io/badge/license-MIT-blue)
![Static Badge](https://img.shields.io/badge/TUI-interface-green)
![Static Badge](https://img.shields.io/badge/platform-linux-blue)

## Installation

### 1. Download the dependencies
- Debian:
```bash
sudo apt install python3 mpv
```
- Arch:
```bash
sudo pacman -Syu python mpv
```
- RHEL:
```bash
sudo dnf install python3 mpv
```

### 2. Get Odeon musicplayer

- At the top of the page, click "Code" and "[Download ZIP](https://github.com/csabitech/odeon-musicplayer/archive/refs/heads/main.zip)"
- Unzip and move "odeon-mp.py" into any directory you want

## Usage

### 1. To make Odeon executable run the following command:
```bash
chmod +x odeon-mp.py
```

### 2. In the terminal, run:
```bash
./odeon-mp.py
```

## Keyboard navigation
```j``` move down<br>
```k``` move up<br>
```space``` pause<br>
```-``` turn volume down<br>
```+``` turn volume up<br>
```m``` mute<br>
```enter``` start<br>
```q``` close

## Features
1. Automatically scans the /home/Music folder to find songs
2. Select the music
3. Play
4. Mute
5. Pause
6. Adjust volume
7. Close
