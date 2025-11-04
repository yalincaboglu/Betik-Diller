
from src.dosya_islemleri import read_csv, write_json, write_text
from src.processing import stats, build_report, clean_data
from pathlib import Path

def main():
 
    BASE_DIR = Path(__file__).resolve().parent.parent 
    

    read_doc = BASE_DIR / "data" / "people.csv"
    

    OUT_DIR = BASE_DIR.parent.parent / "out" 
    OUT_DIR.mkdir(exist_ok=True) 
    
    write_clean_path = OUT_DIR / "people_clean.json"
    write_stats_path = OUT_DIR / "stats.json"
    write_report_path = OUT_DIR / "report.txt"

    print(f"Veri okunuyor: {read_doc}")

    rows = read_csv(read_doc)
    
    if not rows:
        print("Dosya boş veya okunamadı. İşlem durduruluyor.")
        return

    print(f"Toplam {len(rows)} satır okundu. Veri temizleniyor...")

    cleaned_rows = clean_data(rows)
    print(f"{len(cleaned_rows)} adet geçerli kayıt bulundu.")

    st = stats(cleaned_rows)
    print("İstatistikler üretildi.")

    write_json(write_clean_path, cleaned_rows)
    print(f"Temiz veri şuraya yazıldı: {write_clean_path}")

    write_json(write_stats_path, st)
    print(f"İstatistikler şuraya yazıldı: {write_stats_path}")

    report_text = build_report(st)
    write_text(write_report_path, report_text)
    print(f"Rapor şuraya yazıldı: {write_report_path}")
    
    print("\n--- İŞLEM TAMAMLANDI ---")
    print(report_text)


if __name__ == "__main__":
    main()