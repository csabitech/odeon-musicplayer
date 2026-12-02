#!/usr/bin/env python3
import os
import socket
from sqlite3.dbapi2 import connect
import subprocess
import curses
import json
from pathlib import Path

file_extensions = {".mp3", ".flac", ".m4a", ".ogg", ".opus"}
visible_rows = 18
volume_step = 3

class player:
    def __init__(self, folder):
        self.folder = folder
        self.songs = sorted(s for s in folder.rglob("*") if s.suffix.lower() in file_extensions)
        self.volume = 42
        self.muted = False
        self.process = None
        self.paused = False
        self.ipc = f"/tmp/odeon-musicplayer-{os.getpid}.sock"

    def stop(self):
        if self.process and self.process.poll() is None:
            self.process.terminate()
            self.process.wait()
        self.process = None
        self.paused = False

    def send_mpv(self, command):
        try:
            with socket.socket(socket.AF_UNIX) as connection:
                connection.connect(self.ipc)
                connection.sendall((json.dumps(command) + "\n").encode())
        except OSError:
            pass

    def play(self, index):
        self.stop()
        try:
            self.process = subprocess.Popen(
                [
                    "mpv", "--no-video", "--really-quiet", "--input-terminal=no",
                    f"--input-ipc-server={self.ipc}",
                    f"--volume={self.volume}",
                    str(self.songs[index]),
                ],
                stdin = subprocess.DEVNULL,
            )
        except OSError:
            self.process = None

    def set_volume(self, delta):
        self.volume = min(120, max(0, self.volume + delta))
        self.send_mpv({"command": ["set_property", "volume", self.volume]})

    def toggle_mute(self):
        self.muted = not self.muted
        self.send_mpv({"command": ["set_property", "mute", self.muted]})

    def toggle_pause(self):
        if self.process and self.process.poll() is None:
            self.paused = not self.paused
            self.send_mpv({"command": ["set_property", "pause", self.paused]})

    def clean_up(self):
        self.stop()
        if os.path.exists(self.ipc):
            os.remove(self.ipc)

def draw_ui(screen, player, selected):
    screen.erase()
    screen.addnstr(0, 0, "j/k to select | +/- to change volume | Enter to start | Space to pause | q to close", curses.COLS - 1)
    screen.addnstr(1, 0, f"Volume: {player.volume}% | Muted: {'yes' if player.muted else 'no'}", curses.COLS - 1)
    start = max(0, selected - visible_rows // 3)
    end = min(len(player.songs), start + visible_rows)

    for row, index in enumerate(range(start, end), 3):
        name = player.songs[index].relative_to(player.folder)
        marker = ">" if index == selected else " "
        attrs = curses.A_REVERSE if index == selected else 0
        screen.addnstr(row, 0, f"{marker} {name}", curses.COLS - 1, attrs)
    screen.refresh()

def main(screen):
    musicplayer = player(Path.home() / "Music")
    curses.curs_set(0)
    screen.keypad(True)
    screen.timeout(250)

    if not musicplayer.songs:
        screen.addstr(0, 0, f"No music found in {musicplayer.folder}. Press q to close.")
        while screen.getch() != ord("q"):
            pass
        return

    selected = 0
    try:
        while True:
            draw_ui(screen, musicplayer, selected)
            key = screen.getch()

            if key == ord("q"):
                break
            elif key == ord("k"):
                selected = max(0, selected - 1)
            elif key == ord("j"):
                selected = min(len(musicplayer.songs) - 1, selected + 1)
            elif key in (10, 13, curses.KEY_ENTER):
                musicplayer.play(selected)
            elif key == ord("-"):
                musicplayer.set_volume(-volume_step)
            elif key == ord("+"):
                musicplayer.set_volume(volume_step)
            elif key == ord("m"):
                musicplayer.toggle_mute()
            elif key == ord(" "):
                musicplayer.toggle_pause()
    finally:
        musicplayer.clean_up()

if __name__ == "__main__":
    curses.wrapper(main)
