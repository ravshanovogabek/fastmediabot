import os
import re
import asyncio
import yt_dlp
from config import DOWNLOAD_DIR

os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def sanitize_filename(name: str) -> str:
    name = re.sub(r'[<>:"/\\|?*]', "_", name)
    return name[:150]


def _download(url: str, fmt: str):

    ydl_opts = {
        "outtmpl": f"{DOWNLOAD_DIR}/%(title).150s.%(ext)s",
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,

        # 🔥 STABILITY
        "retries": 10,
        "fragment_retries": 10,
        "continuedl": True,
        "nocheckcertificate": True,
    }

    # 🎯 FORMAT TANLASH
    if fmt == "360p":
        ydl_opts["format"] = "bestvideo[height<=360]+bestaudio/best[height<=360]"
    elif fmt == "480p":
        ydl_opts["format"] = "bestvideo[height<=480]+bestaudio/best[height<=480]"
    elif fmt == "720p":
        ydl_opts["format"] = "bestvideo[height<=720]+bestaudio/best[height<=720]"
    elif fmt == "mp3":
        ydl_opts.update({
            "format": "bestaudio/best",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "128"
            }]
        })
    else:
        ydl_opts["format"] = "best"

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:

        info = ydl.extract_info(url, download=True)

        if not info:
            raise Exception("Video topilmadi")

        filename = ydl.prepare_filename(info)

        # 🎵 mp3 fix
        if fmt == "mp3":
            filename = os.path.splitext(filename)[0] + ".mp3"

        dirname = os.path.dirname(filename)
        basename = os.path.basename(filename)

        safe_name = sanitize_filename(basename)
        safe_path = os.path.join(dirname, safe_name)

        if filename != safe_path and os.path.exists(filename):
            os.rename(filename, safe_path)

        return safe_path


async def download_media(url: str, fmt: str):
    loop = asyncio.get_running_loop()
    return await loop.run_in_executor(None, _download, url, fmt)