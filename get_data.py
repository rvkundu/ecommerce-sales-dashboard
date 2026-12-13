from pathlib import Path

DATASET = "olistbr/brazilian-ecommerce"
DATA_DIR = Path(__file__).resolve().parent / "data"


def download() -> None:
    from kaggle.api.kaggle_api_extended import KaggleApi

    api = KaggleApi()
    api.authenticate()
    print(f"Downloading {DATASET} into {DATA_DIR} ...")
    api.dataset_download_files(DATASET, path=str(DATA_DIR), unzip=True)


def main() -> None:
    DATA_DIR.mkdir(exist_ok=True)
    if any(DATA_DIR.glob("*.csv")):
        print("CSV files already in ./data, skipping the download.")
    else:
        download()
    print("Done. Files in ./data:")
    for f in sorted(DATA_DIR.iterdir()):
        print("  -", f.name)


if __name__ == "__main__":
    main()
