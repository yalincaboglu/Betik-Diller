def clean_data(rows: list[dict]) -> list[dict]:
    """
    Adım 3: Veri temizleme işlemini yapar.
    - 'age' değeri olmayan veya sayısal olmayan satırları atlar.
    - 'age' değerini int yapar.
    - 'name' ve 'city' değerlerini kırpar (strip).
    """
    cleaned_rows = []
    for r in rows:
        age = r.get("age")
        

        if not (age and str(age).isdigit()):
            continue
        
        try:
            
            cleaned_record = {
                "name": r.get("name", "").strip(),
                "age": int(age),
                "city": r.get("city", "").strip()
            }
            cleaned_rows.append(cleaned_record)
        except Exception as e:
            print(f"Hata: Kayıt işlenirken sorun oluştu: {r} - Hata: {e}")
            
    return cleaned_rows


def stats(rows: list[dict]) -> dict:
    """
    Adım 4: Temizlenmiş veriden istatistik üretir.
    (Bu fonksiyon artık 'clean_data' tarafından temizlenmiş veri bekler)
    """
    if not rows:
        return {"count": 0, "avg_age": 0, "by_city": {}}

    ages = [r["age"] for r in rows]

    by_city = {}
    for r in rows:
      
        city = r.get("city", "Bilinmeyen") 
        if not city: city = "Bilinmeyen"
        
        by_city[city] = by_city.get(city, 0) + 1

    avg_age = sum(ages) / len(ages) if ages else 0
    
    return {
        "count": len(rows), 
        "avg_age": avg_age, 
        "by_city": by_city
    }


def build_report(st: dict) -> str:
    """İstatistik sözlüğünü metin rapora dönüştürür."""
    lines = []
    lines.append("RAPOR")
    lines.append("------")
    lines.append(f"Geçerli kayıt sayısı: {st['count']}")
    lines.append(f"Ortalama yaş: {st['avg_age']:.2f}")
    lines.append("")
    lines.append("Şehir Dağılımı:")

  
   
    for c, n in sorted(st["by_city"].items(), key=lambda item: item[1], reverse=True):
        lines.append(f"  - {c}: {n}")

    return "\n".join(lines) + "\n"  