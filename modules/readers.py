from pathlib import Path

import pandas as pd


class DataClass:
    def __init__(self):
        self.data = pd.DataFrame()
        print("We are reading your file...")

    def save_file(self, data, path: str | Path) -> bool:
        try:
            self.data = pd.DataFrame(data)
            destination = Path(path)
            destination.parent.mkdir(parents=True, exist_ok=True)
            self.data.to_csv(destination, index=False)
            return True
        except Exception as error:
            print(f"ERROR saving CSV: {error}")
            return False

    def read_file(self, path: str | Path) -> bool:
        try:
            source = Path(path)
            if not source.is_file():
                raise FileNotFoundError(f"CSV file not found: {source}")
            self.data = pd.read_csv(source)
            return True
        except Exception as error:
            print(f"ERROR reading CSV: {error}")
            return False

    def __del__(self):
        print("The reading process has finished.")
