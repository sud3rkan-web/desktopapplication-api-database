import threading
import time
import sys
from api_service import ApiService

class SystemController:
    
    def __init__(self):
        self.api_server = ApiService()

    def sunucuyu_calistir(self):

        motor = threading.Thread(target=self.api_server.calistir, daemon=True)
        motor.start()
        
        print("[SİSTEM] API ve Veritabanı katmanları hazır.")
        time.sleep(2)

        print("\n" + "*"*45)
        print("   CRUD SİSTEMİ - SUNUCU ÇALIŞIYOR   ")
        print("*"*45)
        print("Masaüstü uygulaması için yeni bir terminalde:")
        print(">> py desktop_app.py")
        print("*"*45)

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nSunucu durduruluyor...")
            sys.exit()

if __name__ == "__main__":
    yonetici = SystemController()
    yonetici.sunucuyu_calistir()
