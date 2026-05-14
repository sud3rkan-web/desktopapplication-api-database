import psycopg2
from psycopg2 import extras

class DatabaseManager:
    def __init__(self):
        self.__config = {
            "dbname": "robotik_db",
            "user": "postgres",
            "password": "5432", 
            "host": "localhost",
            "port": "5432"
        }

    def _baglanti_kur(self):
        try:
            return psycopg2.connect(**self.__config)
        except Exception as e:
            print(f"\n[DB KRİTİK]: Bağlantı hatası: {e}")
            return None

    def veri_cek(self):
        conn = self._baglanti_kur()
        if not conn: return []
        try:
            with conn:
                with conn.cursor(cursor_factory=extras.RealDictCursor) as cur:
                    cur.execute("SELECT * FROM veriler ORDER BY id ASC")
                    return cur.fetchall()
        except Exception as e:
            print(f"[DB HATA]: {e}"); return []
        finally: conn.close()

    def veri_ekle(self, isim, deger):
        conn = self._baglanti_kur()
        if not conn: return False
        try:
            with conn:
                with conn.cursor() as cur:
                    cur.execute("INSERT INTO veriler (isim, deger) VALUES (%s, %s)", (isim, deger))
                    conn.commit(); return True
        except Exception as e:
            print(f"[DB HATA]: {e}"); return False
        finally: conn.close()

    def veri_sil(self, veri_id):
        conn = self._baglanti_kur()
        if not conn: return False
        try:
            with conn:
                with conn.cursor() as cur:
                    cur.execute("DELETE FROM veriler WHERE id = %s", (veri_id,))
                    if cur.rowcount == 0: return False 
                    conn.commit(); return True
        except Exception as e:
            print(f"[DB HATA]: Silme işlemi başarısız: {e}"); return False
        finally: conn.close()
