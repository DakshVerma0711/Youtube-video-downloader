  # Advanced YouTube Video Downloader

A desktop GUI application built with **Python**, **Tkinter**, and **yt-dlp** to download YouTube videos, audio (MP3), and playlists easily.

## Features
- **GUI Interface:** Clean desktop window built with Tkinter
- **Fetch Title:** Preview video title before downloading
- **Video & Audio Modes:** Download best quality MP4 video or extract audio as MP3
- **Playlist Support:** Option to download single videos or full playlists
- **Live Progress:** Real-time download percentage and status updates using multi-threading
- **Custom Save Location:** Choose any destination folder via file dialog

## Tech Stack
- **Python 3**
- **Tkinter** (GUI)
- **yt-dlp** (Video/Audio downloading)
- **Threading** (Non-blocking UI during downloads)
- **FFmpeg** (Required for merging video/audio and MP3 conversion)

## Prerequisites
Make sure you have **FFmpeg** installed and added to your system PATH if you want to download MP3 audio or merge high-quality MP4 video + audio streams.

## How to Run Locally
1. Clone or download this repository:
   ```bash
   git clone https://github.com/DakshVerma0711/Youtube-video-downloader.git
   ```
2. Navigate into the project folder:
   ```bash
   cd Youtube-video-downloader
   ```
3. Install the required library:
   ```bash
   pip install -r requirement.txt
   ```
4. Run the application:
   ```bash
   python main.py
   ```
