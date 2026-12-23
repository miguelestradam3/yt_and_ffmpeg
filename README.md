# YouTube Music Downloader

A Python batch downloader that reads YouTube URLs from `data/list.csv`, downloads the best available audio stream with **yt-dlp**, and uses **FFmpeg** to convert it to M4A/AAC.

Only download audio that you own or are authorized to download, and follow the applicable YouTube terms and copyright laws.

## Features

- Reads multiple URLs from `data/list.csv`.
- Downloads the best available audio stream.
- Converts audio to `.m4a` using the FFmpeg executable.
- AAC, 256 kbps, 44.1 kHz.
- Writes title, artist/uploader, and `YouTube` album metadata.
- Saves finished files in `Musica/`.
- Continues to the next URL if one download fails.
- Uses temporary source files and cleans them up automatically.

## Requirements

- Python 3.11 or newer.
- FFmpeg and `ffprobe` installed and available through `PATH`.
- Deno 2.3.0 or newer (recommended JavaScript runtime for current yt-dlp YouTube support).

## Setup (Windows)

Open PowerShell in the project folder.

### 1. Create and activate a virtual environment (recommended)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run the commands below using `.venv\Scripts\python.exe` directly.

### 2. Install Python dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The `yt-dlp[default]` extra installs yt-dlp's matching EJS challenge-solver package.

### 3. Install Deno

Install Deno using the official Windows installer:

```powershell
irm https://deno.land/install.ps1 | iex
```

Close and reopen PowerShell, then verify:

```powershell
deno --version
```

Deno must be version 2.3.0 or newer for current yt-dlp releases.

### 4. Install FFmpeg

Install FFmpeg and add its `bin` directory to your Windows `PATH`. Verify:

```powershell
ffmpeg -version
ffprobe -version
```

### 5. Add URLs

Edit `data/list.csv`:

```csv
Link
https://www.youtube.com/watch?v=VIDEO_ID
https://www.youtube.com/watch?v=ANOTHER_VIDEO_ID
```

### 6. Run

```powershell
python main.py
```

Converted files are saved in `Musica/`.

## Linux / macOS

Install Python 3.11+, Deno 2.3.0+, and FFmpeg using your package manager or the official installation instructions. Then:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

## Troubleshooting

### `ffmpeg` was not found

Install FFmpeg and ensure the directory containing the `ffmpeg` executable is on `PATH`. Open a new terminal after changing `PATH`.

### yt-dlp reports that no JavaScript runtime is available

Install Deno 2.3.0 or newer, reopen the terminal, and check `deno --version`. The yt-dlp EJS scripts are installed through `yt-dlp[default]`.

### YouTube reports bot verification, HTTP 403, or HTTP 429

yt-dlp cannot guarantee access to every video or network. Do not repeatedly retry requests. Check that the video plays normally in a browser, update the project dependencies, and wait if YouTube has temporarily rate-limited the connection. A browser working does not guarantee that automated requests from the same network will be accepted.

### A URL fails but the others download

The program reports each failed URL and continues processing the remaining rows.

## Project structure

```text
youtube/
├── data/
│   └── list.csv
├── modules/
│   ├── __init__.py
│   ├── readers.py
│   └── youtube.py
├── Musica/
├── main.py
├── requirements.txt
└── README.md
```
