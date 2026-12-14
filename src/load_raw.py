import urllib.request

import pandas as pd

from src.config import OWID_FILE, OWID_URL, RAW_DIR
from src.db import engine


def download(force: bool = False) -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    if OWID_FILE.exists() and not force:
        print(f"Using existing file: {OWID_FILE}")
        return
    urllib.request.urlretrieve(OWID_URL, OWID_FILE)
    print(f"Downloaded -> {OWID_FILE}")


def load_raw() -> int:
    df = pd.read_csv(OWID_FILE)
    df.to_sql("raw_owid_energy", engine, if_exists="replace", index=False, chunksize=5_000)
    print(f"Loaded {len(df):,} rows, {df.shape[1]} columns into raw_owid_energy")
    return len(df)


if __name__ == "__main__":
    download()
    load_raw()