import tkinter as tk
from tkinter import messagebox
from db import init_db, fetch_videos
from downloader import download_video

# Initialize DB
init_db()

def handle_download():
    url = url_entry.get()
    if not url:
        messagebox.showerror("Error", "Please enter a YouTube URL")
        return
    
    try:
        title, resolution, file_path = download_video(url)
        messagebox.showinfo("Success", f"Downloaded: {title}")
        load_videos()
    except Exception as e:
        messagebox.showerror("Error", str(e))

def load_videos():
    video_list.delete(0, tk.END)
    for row in fetch_videos():
        video_list.insert(tk.END, f"{row[0]} ({row[1]}) - {row[2]}")

# GUI Setup
root = tk.Tk()
root.title("YouTube Downloader (yt-dlp)")

tk.Label(root, text="Enter YouTube URL:").pack()
url_entry = tk.Entry(root, width=50)
url_entry.pack()

tk.Button(root, text="Download", command=handle_download).pack()

video_list = tk.Listbox(root, width=80, height=10)
video_list.pack()

load_videos()

root.mainloop()