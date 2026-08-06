import os
import shutil
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

try:
    import yt_dlp
except ImportError:
    yt_dlp = None


def find_local_ffmpeg():
    """Look for a portable ffmpeg binary near this script, or on PATH."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    exe_name = "ffmpeg.exe" if os.name == "nt" else "ffmpeg"

    candidates = [
        os.path.join(script_dir, exe_name),
        os.path.join(script_dir, "ffmpeg_bin", exe_name),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return os.path.dirname(path)

    system_path = shutil.which("ffmpeg")
    if system_path:
        return os.path.dirname(system_path)

    return None


class DownloaderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube Downloader")
        self.root.geometry("520x350")
        self.root.resizable(False, False)

        self.output_dir = tk.StringVar(value=os.path.abspath("downloads"))
        self.audio_only = tk.BooleanVar(value=False)
        self.status_text = tk.StringVar(value="Ready.")
        self.ffmpeg_dir = find_local_ffmpeg()

        self._build_ui()

        if self.ffmpeg_dir:
            self.ffmpeg_label.config(
                text="✅ ffmpeg found — full quality merging enabled",
                fg="#1a7f37",
            )
        else:
            self.ffmpeg_label.config(
                text="⚠️ ffmpeg not found — limited to 720p / raw audio (see instructions)",
                fg="#b35900",
            )

        if yt_dlp is None:
            messagebox.showerror(
                "Missing dependency",
                "yt-dlp is not installed.\n\nInstall it with:\n    pip install yt-dlp",
            )

    def _build_ui(self):
        pad = {"padx": 12, "pady": 6}

        tk.Label(self.root, text="YouTube Downloader", font=("Segoe UI", 16, "bold")).pack(pady=(15, 5))

        # URL entry
        url_frame = tk.Frame(self.root)
        url_frame.pack(fill="x", **pad)
        tk.Label(url_frame, text="Video URL:").pack(anchor="w")
        self.url_entry = tk.Entry(url_frame, width=60)
        self.url_entry.pack(fill="x", pady=4)

        # Output folder
        folder_frame = tk.Frame(self.root)
        folder_frame.pack(fill="x", **pad)
        tk.Label(folder_frame, text="Save to:").pack(anchor="w")
        inner = tk.Frame(folder_frame)
        inner.pack(fill="x")
        tk.Entry(inner, textvariable=self.output_dir, width=48).pack(side="left", fill="x", expand=True)
        tk.Button(inner, text="Browse...", command=self.browse_folder).pack(side="left", padx=(6, 0))

        # Audio-only checkbox
        tk.Checkbutton(self.root, text="Audio only", variable=self.audio_only).pack(anchor="w", padx=12, pady=(6, 0))

        # ffmpeg status label
        self.ffmpeg_label = tk.Label(self.root, text="", font=("Segoe UI", 9))
        self.ffmpeg_label.pack(anchor="w", padx=12, pady=(2, 0))

        # Download button
        self.download_btn = tk.Button(
            self.root, text="Download", command=self.start_download,
            bg="#c4302b", fg="white", font=("Segoe UI", 11, "bold"), height=1
        )
        self.download_btn.pack(pady=12, ipadx=10, ipady=4)

        # Progress bar
        self.progress = ttk.Progressbar(self.root, orient="horizontal", length=460, mode="determinate")
        self.progress.pack(pady=(0, 6))

        # Status label
        tk.Label(self.root, textvariable=self.status_text, fg="gray20").pack()

    def browse_folder(self):
        folder = filedialog.askdirectory(initialdir=self.output_dir.get())
        if folder:
            self.output_dir.set(folder)

    def start_download(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showwarning("Missing URL", "Please paste a YouTube URL first.")
            return
        if yt_dlp is None:
            messagebox.showerror("Missing dependency", "yt-dlp is not installed.\nRun: pip install yt-dlp")
            return

        self.download_btn.config(state="disabled")
        self.progress["value"] = 0
        self.status_text.set("Starting...")

        thread = threading.Thread(target=self.run_download, args=(url,), daemon=True)
        thread.start()

    def run_download(self, url):
        output_path = self.output_dir.get() or "downloads"
        os.makedirs(output_path, exist_ok=True)

        ydl_opts = {
            "outtmpl": os.path.join(output_path, "%(title)s.%(ext)s"),
            "progress_hooks": [self.progress_hook],
            "noplaylist": True,
        }

        if self.ffmpeg_dir:
            # Full quality path: ffmpeg available, so merge separate
            # video+audio streams (up to 4K) and convert audio to mp3.
            ydl_opts["ffmpeg_location"] = self.ffmpeg_dir
            if self.audio_only.get():
                ydl_opts.update({
                    "format": "bestaudio/best",
                    "postprocessors": [{
                        "key": "FFmpegExtractAudio",
                        "preferredcodec": "mp3",
                        "preferredquality": "192",
                    }],
                })
            else:
                ydl_opts.update({
                    "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
                    "merge_output_format": "mp4",
                })
        else:
            # No ffmpeg: use YouTube's pre-merged progressive streams
            # (capped ~720p) and raw audio (no mp3 conversion).
            if self.audio_only.get():
                ydl_opts["format"] = "bestaudio[ext=m4a]/bestaudio/best"
            else:
                ydl_opts["format"] = "best[ext=mp4]/best"

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            self.root.after(0, self.on_success, output_path)
        except Exception as e:
            self.root.after(0, self.on_error, str(e))

    def progress_hook(self, d):
        if d["status"] == "downloading":
            percent_str = d.get("_percent_str", "0%").strip().replace("%", "")
            try:
                percent = float(percent_str)
            except ValueError:
                percent = 0
            speed = d.get("_speed_str", "").strip()
            eta = d.get("_eta_str", "").strip()
            self.root.after(0, self._update_progress, percent, f"Downloading... {percent:.1f}% at {speed}, ETA {eta}")
        elif d["status"] == "finished":
            self.root.after(0, self._update_progress, 100, "Processing file...")

    def _update_progress(self, percent, text):
        self.progress["value"] = percent
        self.status_text.set(text)

    def on_success(self, output_path):
        self.status_text.set("✅ Download complete!")
        self.download_btn.config(state="normal")
        messagebox.showinfo("Done", f"Download complete!\nSaved in:\n{os.path.abspath(output_path)}")

    def on_error(self, error_msg):
        self.status_text.set("❌ Download failed.")
        self.download_btn.config(state="normal")
        messagebox.showerror("Download failed", error_msg)


def main():
    root = tk.Tk()
    app = DownloaderApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
