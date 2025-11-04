from pathlib import Path
from .dekorator import timer, required_column
import csv, json


@required_column(requireds={"name", "age", "city"})
@timer
def read_csv(path):
    """
    Verilen yoldan bir CSV dosyasını okur ve satırları 
    Dict listesi olarak döndürür.
    """
    try:
        with Path(path).open("r", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"Hata: {path} dosyası bulunamadı.")
        return []
    except Exception as e:
        print(f"Hata: {path} okunurken bir hata oluştu: {e}")
        return []

@timer
def write_json(path, obj):
    """Verilen Python objesini (dict, list) JSON dosyası olarak yazar."""
    with Path(path).open("w", encoding="utf-8") as f:
        json.dump(obj, f, indent=4, ensure_ascii=False)

@timer
def write_text(path, text):
    """Verilen metni .txt dosyası olarak yazar."""
    Path(path).write_text(text, encoding="utf-8")