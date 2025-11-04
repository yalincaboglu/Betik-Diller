from functools import wraps
import time

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        t0 = time.perf_counter()
        result = func(*args, **kwargs)
        total_time = time.perf_counter() - t0
        print(f"Fonksiyon '{func.__name__}' toplam süre: {total_time:.4f} sn")
        return result
    return wrapper


def required_column(requireds: set[str]):
    """
    Bir CSV'den okunan satır listesini alan fonksiyonlar için dekoratör.
    İlk satırın başlıklarını (keys) kontrol eder ve zorunlu sütunların
    mevcut olup olmadığını doğrular.
    """
    def deco(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
          
 
            rows = func(*args, **kwargs)
            
            if not rows:
           
                print("Uyarı: CSV dosyası boş veya sadece başlık satırı içeriyor.")
                return rows

      
            keys = set(rows[0].keys())

            missing = requireds - keys
            if missing:
                raise ValueError(f"Eksik zorunlu kolon(lar): {', '.join(missing)}")

            return rows
        return wrapper
    return deco

