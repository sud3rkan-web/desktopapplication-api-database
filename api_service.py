from flask import Flask, jsonify, request, make_response
from database_manager import DatabaseManager
import datetime

class ApiService:
    def __init__(self):
        self.app = Flask(__name__)
        self.db = DatabaseManager()
        self.__rotalari_yukle()

    def __log_istek(self, metod, endpoint):
        zaman = datetime.datetime.now().strftime("%H:%M:%S")
        print(f"[API LOG - {zaman}] {metod} isteği: {endpoint}")

    def __rotalari_yukle(self):
        @self.app.route('/api/veriler', methods=['GET'])
        def listele():
            self.__log_istek("GET", "/api/veriler")
            return jsonify(self.db.veri_cek()), 200

        @self.app.route('/api/ekle', methods=['POST'])
        def ekle():
            self.__log_istek("POST", "/api/ekle")
            paket = request.get_json()
            if self.db.veri_ekle(paket['isim'], paket['deger']):
                return make_response(jsonify({"durum": "basarili"}), 201)
            return make_response(jsonify({"durum": "hata"}), 500)

        @self.app.route('/api/sil/<int:id>', methods=['DELETE'])
        def sil(id):
            self.__log_istek("DELETE", f"/api/sil/{id}")
            if self.db.veri_sil(id):
                return make_response(jsonify({"mesaj": "Kayit silindi"}), 200)
            return make_response(jsonify({"hata": "Kayit bulunamadi"}), 404)

    def calistir(self):
        print("\n" + "="*45 + "\n [SUNUCU] API AKTİF (PORT: 5000) \n" + "="*45)
        self.app.run(host="127.0.0.1", port=5000, debug=False)
