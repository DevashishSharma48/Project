import yt_dlp
from db import insert_video

def download_video(url):
    ydl_opts = {
        'outtmpl': 'downloads/%(title)s.%(ext)s',
        'format': 'bestvideo+bestaudio/best'
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        title = info.get("title", "Unknown")
        resolution = info.get("format", "Unknown")
        ext = info.get("ext", "mp4")
        file_path = f"downloads/{title}.{ext}"
        
        insert_video(title, url, resolution, file_path)
        return title, resolution, file_path