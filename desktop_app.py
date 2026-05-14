import requests
import os

class BaseClient:
    def __init__(self, url):
        self.url = url
    
    def log_yaz(self, mesaj):
        print(f"[SİSTEM MESAJI]: {mesaj}")

class DesktopInterface(BaseClient):
    def __init__(self, url):
        super().__init__(url)

    def listele(self):
        try:
            res = requests.get(f"{self.url}/veriler", timeout=5)
            if res.status_code == 200:
                print("\n" + "-" * 35 + "\n   KAYITLI VERİLER   \n" + "-" * 35)
                veriler = res.json()
                if not veriler:
                    print("Sistemde kayıtlı veri bulunmamaktadır.")
                else:
                    for v in veriler:
                        print(f"ID: {v['id']:<4} | {v['isim']:<15} | Değer: {v['deger']}")
                print("-" * 35)
        except:
            print("\n[!] Hata: API Kapalı!")

    def ekle(self):
        print("\n--- YENİ KAYIT (İptal için '0' yazın) ---")
        ad = input("İsim: ")
        if ad == "0": return # Ana menüye döner

        try:
            sayi_input = input(f"'{ad}' için Değer (İptal için '0'): ")
            if sayi_input == "0": return
            
            sayi = int(sayi_input)
            res = requests.post(f"{self.url}/ekle", json={"isim": ad, "deger": sayi})
            if res.status_code == 201: 
                self.log_yaz(f"'{ad}' başarıyla eklendi.")
        except ValueError:
            print("\n[HATA] Geçersiz giriş! Ana menüye dönülüyor...")

    def sil(self):
        print("\n--- KAYIT SİLME (İptal için '0' yazın) ---")
        try:
            v_id_input = input("Silinecek Kayıt ID: ")
            if v_id_input == "0": return
            
            v_id = int(v_id_input)
            res = requests.delete(f"{self.url}/sil/{v_id}")
            if res.status_code == 200:
                self.log_yaz(f"ID {v_id} olan kayıt sistemden temizlendi.")
            else:
                print(f"\n[!] Hata: {res.json().get('hata')}")
        except ValueError:
            print("\n[HATA] Geçersiz ID! Ana menüye dönülüyor...")

    def baslat(self):
        while True:
            print("\n[1] Listele | [2] Ekle | [3] Sil | [4] Çıkış")
            secim = input("Seçim: ")
            if secim == "1": self.listele()
            elif secim == "2": self.ekle()
            elif secim == "3": self.sil()
            elif secim == "4": 
                print("Sistemden çıkılıyor...")
                break
            else: print(f"\n[!] Hatalı Giriş: {secim}")

if __name__ == "__main__":
    yonetici = SystemController()
    yonetici.sunucuyu_calistir()
