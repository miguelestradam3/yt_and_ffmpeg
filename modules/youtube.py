import os
import re
import subprocess
import tempfile
from pathlib import Path

from yt_dlp import YoutubeDL


class YoutubeClass:
    """Download authorized YouTube audio and convert it to tagged M4A with FFmpeg."""

    def __init__(self, output_dir: Path | str = "Musica"):
        self.output_dir = Path(output_dir).expanduser().resolve()
        self.output_dir.mkdir(parents=True, exist_ok=True)
        print("The music download process has started...")

    @staticmethod
    def _safe_filename(title: str) -> str:
        # Remove characters that Windows does not allow in file names.
        safe = re.sub(r'[<>:"/\\\\|?*\\x00-\\x1f]', "_", title).strip().rstrip(".")
        return safe or "youtube_audio"

    @staticmethod
    def _find_downloaded_file(info: dict, ydl: YoutubeDL, temp_dir: Path) -> Path:
        # yt-dlp normally provides the final path in requested_downloads.
        for item in info.get("requested_downloads") or []:
            filepath = item.get("filepath")
            if filepath and Path(filepath).is_file():
                return Path(filepath)

        # Fallback for extractor/version differences.
        prepared = Path(ydl.prepare_filename(info))
        if prepared.is_file():
            return prepared

        candidates = [p for p in temp_dir.glob("source.*") if p.is_file()]
        if candidates:
            return candidates[0]

        raise FileNotFoundError("yt-dlp reported success, but the downloaded audio file was not found.")

    def download_video(self, url: str) -> bool:
        url = str(url).strip()
        if not url:
            print("ERROR: Empty URL.")
            return False

        downloaded = None

        try:
            # Keep the source file temporary; FFmpeg performs the final M4A conversion.
            with tempfile.TemporaryDirectory(prefix="youtube_audio_") as temporary:
                temp_dir = Path(temporary)

                ydl_options = {
                    "format": "bestaudio/best",
                    "outtmpl": str(temp_dir / "source.%(ext)s"),
                    "noplaylist": True,
                    "quiet": False,
                    "no_warnings": False,
                    "retries": 3,
                    "fragment_retries": 3,
                    "overwrites": True,
                }

                # yt-dlp uses its EJS challenge solver plus a supported JavaScript
                # runtime (Deno is recommended) for current YouTube extraction.
                with YoutubeDL(ydl_options) as ydl:
                    info = ydl.extract_info(url, download=True)
                    if not info:
                        raise RuntimeError("yt-dlp did not return video information.")

                    downloaded = self._find_downloaded_file(info, ydl, temp_dir)

                title = info.get("title") or "youtube_audio"
                artist = info.get("artist") or info.get("uploader") or info.get("channel") or "Unknown artist"
                safe_title = self._safe_filename(title)
                output = self.output_dir / f"{safe_title}.m4a"

                # Keep the requested FFmpeg execution and audio settings.
                command = [
                    "ffmpeg",
                    "-y",
                    "-i", str(downloaded),
                    "-vn",
                    "-c:a", "aac",
                    "-b:a", "256k",
                    "-ar", "44100",
                    "-movflags", "+faststart",

                    # Apple-compatible metadata
                    "-metadata", f"title={title}",
                    "-metadata", f"artist={artist}",
                    "-metadata", "album=YouTube",

                    str(output),
                ]

                subprocess.run(command, check=True)

            # TemporaryDirectory removes the downloaded source after FFmpeg completes.
            print("Done:", output)
            return True

        except FileNotFoundError as error:
            if str(error).lower().startswith("ffmpeg"):
                print("ERROR: FFmpeg was not found. Install FFmpeg and add its bin folder to PATH.")
            else:
                print(f"ERROR: {error}")
            return False
        except subprocess.CalledProcessError as error:
            print(f"ERROR: FFmpeg failed with exit code {error.returncode}.")
            return False
        except Exception as error:
            print(f"ERROR downloading {url}: {error}")
            return False

    def __del__(self):
        print("The music download process has finished.")
