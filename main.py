import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import yt_dlp
import threading

def browse_folder():
    folder_selected = filedialog.askdirectory()
    path_var.set(folder_selected)

def update_status(text):
    status_var.set(text)
    root.update_idletasks()

def progress_hook(d):
    if d['status'] == 'downloading':
        percent = d.get('_percent_str', '0%').strip()
        progress_var.set(percent)
        update_status(f"Downloading... {percent}")
    elif d['status'] == 'finished':
        update_status("Processing...")

def fetch_info():
    url = url_var.get()
    if not url:
        messagebox.showerror("Error", "Enter URL first")
        return

    try:
        with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
            info = ydl.extract_info(url, download=False)
            title_var.set(info.get('title', 'Unknown Title'))
            update_status("Video info loaded")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def download_video():
    thread = threading.Thread(target=start_download)
    thread.start()

def start_download():
    url = url_var.get()
    path = path_var.get()

    if not url:
        messagebox.showerror("Error", "Please enter a URL")
        return

    if not path:
        messagebox.showerror("Error", "Please select a folder")
        return

    is_audio = audio_var.get()
    is_playlist = playlist_var.get()

    ydl_opts = {
        'outtmpl': f'{path}/%(title)s.%(ext)s',
        'progress_hooks': [progress_hook],
        'noplaylist': not is_playlist,
    }

    if is_audio:
        ydl_opts.update({
            'format': 'bestaudio',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
            }],
        })
    else:
        ydl_opts.update({
            'format': 'bestvideo+bestaudio/best',
            'merge_output_format': 'mp4',
        })

    try:
        update_status("Starting download...")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        update_status("Download completed!")
        messagebox.showinfo("Success", "Download completed!")
    except Exception as e:
        update_status("Error occurred")
        messagebox.showerror("Error", str(e))


# GUI Setup
root = tk.Tk()
root.title("Advanced YouTube Downloader")
root.geometry("600x350")

url_var = tk.StringVar()
path_var = tk.StringVar()
title_var = tk.StringVar()
status_var = tk.StringVar(value="Idle")
progress_var = tk.StringVar(value="0%")
audio_var = tk.BooleanVar()
playlist_var = tk.BooleanVar()

# URL
tk.Label(root, text="Video / Playlist URL:").pack(pady=5)
tk.Entry(root, textvariable=url_var, width=70).pack()

# Fetch info
tk.Button(root, text="Fetch Title", command=fetch_info).pack(pady=5)
tk.Label(root, textvariable=title_var, fg="blue").pack()

# Folder
tk.Label(root, text="Save to:").pack(pady=5)
frame = tk.Frame(root)
frame.pack()
tk.Entry(frame, textvariable=path_var, width=50).pack(side=tk.LEFT, padx=5)
tk