import sys
from pathlib import Path

from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError


def download_mp3(url: str, folder: str = "downloads") -> None:
    Path(folder).mkdir(parents=True, exist_ok=True)

    options = {
        "format": "bestaudio/best",
        "outtmpl": f"{folder}/%(title)s.%(ext)s",
        "noplaylist": True,  # download one video, not the whole playlist
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
    }

    with YoutubeDL(options) as ydl:
        ydl.download([url])


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else input("YouTube URL: ").strip()

    try:
        download_mp3(url)
        print("Done. Check the 'downloads' folder.")
    except DownloadError as error:
        print(f"Download failed: {error}")
        sys.exit(1)
