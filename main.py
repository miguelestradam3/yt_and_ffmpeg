from pathlib import Path

from modules.readers import DataClass
from modules.youtube import YoutubeClass


# Resolve paths relative to this file, not the terminal's current directory.
BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "data" / "list.csv"
OUTPUT_DIR = BASE_DIR / "Musica"


def main() -> None:
    data = DataClass()

    if not data.read_file(path=INPUT_FILE):
        raise SystemExit("Could not read data/list.csv. Check that the file exists and contains a 'Link' column.")

    if "Link" not in data.data.columns:
        raise SystemExit("The CSV file must contain a column named 'Link'.")

    links = data.data["Link"].dropna().astype(str).str.strip()
    links = [link for link in links if link]

    if not links:
        raise SystemExit("No YouTube URLs were found in data/list.csv.")

    downloader = YoutubeClass(output_dir=OUTPUT_DIR)
    successes = 0

    for index, link in enumerate(links, start=1):
        print(f"\n[{index}/{len(links)}] Processing: {link}")
        if downloader.download_video(link):
            successes += 1

    print(f"\nFinished: {successes}/{len(links)} downloads completed.")
    print(f"Output folder: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
