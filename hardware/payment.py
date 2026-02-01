import time
from hardware.logger import log

def request_payment(price):
    log(f"TEST MODU: {price}₺ ödeme simüle ediliyor")
    time.sleep(2)  # Kart okutuluyormuş hissi
    return True    # HER ZAMAN BAŞARILI

def q3_status():
    # Şimdilik simülasyon
    return True
