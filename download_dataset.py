import requests
from pathlib import Path

FILE_ID = "1Nhp61CMA_cCWQdN7EfBWRbhcvjtIO4jW"

DEST_PATH = Path("datasets/real_estate.csv")

BASE_URL = "https://drive.google.com/uc?export=download"

def download_from_gdrive(file_id: str, dest_path: Path):
    """Скачать файл с Google Drive по file_id."""
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    url = f"{BASE_URL}&id={file_id}"
    print(f"Скачиваю {url} -> {dest_path}")

    session = requests.Session()
    response = session.get(url, stream=True)
    response.raise_for_status()

    # Обход предупреждения/подтверждения скачивания больших файлов
    if "download_warning" in response.cookies:
        confirm = response.cookies["download_warning"]
        response = session.get(url + f"&confirm={confirm}", stream=True)
        response.raise_for_status()

    with open(dest_path, "wb") as f:
        for chunk in response.iter_content(32768):
            if chunk:
                f.write(chunk)

    size_mb = dest_path.stat().st_size / 1e6
    print(f"Готово: {dest_path} ({size_mb:.2f} MB)")

if __name__ == "__main__":
    download_from_gdrive(FILE_ID, DEST_PATH)