import yt_dlp
import os

try:
    url = input("Enter YouTube URL: ").strip()
    path = input("Enter folder path: ").strip()

    # Check folder exists
    if not os.path.exists(path):
        print("❌ Folder not found!")
        exit()

    ydl_opts = {
        'outtmpl': f'{path}/%(title)s.%(ext)s',
        'noplaylist': True
    }

    print("Downloading... ⏳")

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    print("✅ Download completed!")

except Exception as e:
    print("❌ Error:", e)