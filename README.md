# 🎬 YouTube Downloader

A lightweight desktop GUI for downloading YouTube videos or extracting audio, built with Python, [`yt-dlp`](https://github.com/yt-dlp/yt-dlp), and Tkinter. No command-line wrangling required — paste a link, pick a format, and go.

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)

## ✨ Features

- 📋 Paste any YouTube URL and download it
- 🎥 Choose **video (MP4)** or **audio-only** output
- 📁 Pick your own save folder
- 📊 Live progress bar with download speed and ETA
- ⚙️ Works out of the box — full quality unlocked automatically if `ffmpeg` is present

## 🚀 Getting Started

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. (Optional) Add ffmpeg for full quality

| Without ffmpeg | With ffmpeg |
|---|---|
| Capped at 720p video, raw (non-MP3) audio | Full 1080p/4K video, MP3 audio conversion |

No install or PATH setup needed — just drop the binary next to the script (or in an `ffmpeg_bin` subfolder) and the app will detect it automatically.

- **Windows:** Grab the "essentials" build from [gyan.dev/ffmpeg/builds](https://www.gyan.dev/ffmpeg/builds/), extract it, and copy `ffmpeg.exe` from the `bin` folder into the project folder.
- **macOS:** Static build from [evermeet.cx/ffmpeg](https://evermeet.cx/ffmpeg/)
- **Linux:** Static build from [johnvansickle.com/ffmpeg](https://johnvansickle.com/ffmpeg/)

### 3. Run it
```bash
python youtube_downloader_gui.py
```

## 📂 Project Files

| File | Description |
|---|---|
| `youtube_downloader_gui.py` | Main GUI application |

## ⚠️ Notes & Limitations

- Supports single videos only — playlist downloading isn't supported yet.
- Please respect YouTube's Terms of Service and copyright law. Only download content you have the right to.

## 🛠️ Built With

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) — video/audio extraction
- [Tkinter](https://docs.python.org/3/library/tkinter.html) — GUI framework

## 🤝 Contributing

Issues and pull requests are welcome! If you'd like to add playlist support, a dark mode, or other features, feel free to open a PR.

## 📄 License

No license has been specified for this project. That means all rights are reserved by default — others can view the code, but can't legally reuse, modify, or distribute it without your permission.

If you'd like people to be able to freely use or build on this project, consider adding a license such as [MIT](https://choosealicense.com/licenses/mit/) (very permissive) or [GPLv3](https://choosealicense.com/licenses/gpl-3.0/) (requires derivatives to stay open source). GitHub has a simple guide for [adding a license](https://docs.github.com/en/repositories/managing-your-repository-settings-and-features/customizing-your-repository/licensing-a-repository).
