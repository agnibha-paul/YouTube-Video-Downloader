# YouTube Downloader

A simple Python GUI app for downloading YouTube videos, built with `yt-dlp` and Tkinter.

## Features
- Paste a YouTube URL and download as video (MP4) or audio only
- Choose your save folder
- Live progress bar with speed/ETA
- Works with or without ffmpeg (see below)

## Setup

1. **Install Python dependencies:**
   ```
   pip install -r requirements.txt
   ```

2. **(Optional but recommended) Add ffmpeg for full quality:**

   Without ffmpeg, downloads are capped at 720p video and raw (non-MP3) audio.
   With ffmpeg, you get full quality (1080p/4K) and MP3 audio conversion.

   - **Windows:** Download the "essentials" build from https://www.gyan.dev/ffmpeg/builds/, extract it, and copy `ffmpeg.exe` from the `bin` folder into this project's folder (or into a subfolder named `ffmpeg_bin`).
   - **Mac:** Download a static build from https://evermeet.cx/ffmpeg/
   - **Linux:** Download a static build from https://johnvansickle.com/ffmpeg/

   No installation or PATH changes needed — the app automatically detects `ffmpeg.exe` / `ffmpeg` if it's sitting next to the script.

3. **Run the app:**
   ```
   python youtube_downloader_gui.py
   ```

## Files
- `youtube_downloader_gui.py` — GUI version (recommended)
- `youtube_downloader.py` — command-line version
- `requirements.txt` — Python dependencies

## Notes
- Only downloads single videos, not playlists.
- Respect YouTube's Terms of Service and copyright law — only download content you have the right to.
