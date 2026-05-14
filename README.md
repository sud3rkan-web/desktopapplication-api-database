# desktopapplication-api-database

#BU ÇALIŞMA YUNUS EMRE BAYBURTLU,DEFNE KOÇ VE HAVVA SUDE ERKAN'A AİTTİR.

- Projenin Amacı ve Özellikleri
Proje, verilerin güvenli bir şekilde saklanması, işlenmesi ve son kullanıcıya sunulması süreçlerini uçtan uca simüle etmek amacıyla geliştirilmiştir.

Modüler Mimari: Veritabanı, sunucu ve istemci kodları birbirinden tamamen bağımsız çalışır.

Veri Güvenliği: SQL Injection saldırılarına karşı parametreli sorgular (parameterized queries) kullanılmıştır.

Gerçek Zamanlı İletişim: İstemci ve sunucu arasında JSON formatında RESTful haberleşme sağlanır.

Çoklu İş Parçacığı (Multi-threading): Sunucu katmanı ana programı kilitlemeden arka planda (daemon thread) çalışır.

- Kullanılan Teknolojiler
Dil: Python 3.x
Veritabanı: PostgreSQL (psycopg2 sürücüsü ile)
Web Framework: Flask (REST API için)
İletişim: HTTP/JSON (Requests kütüphanesi ile)
Eşzamanlılık: Threading modülü

- Modül Yapısı ve Görevleri
1)database_manager.py	Veri Katmanı: PostgreSQL bağlantısını yönetir, SQL sorgularını (CRUD) çalıştırır ve verileri "Dictionary" formatında döndürür.
2)api_service.py	Mantık Katmanı: Flask tabanlı HTTP sunucusudur. Gelen istekleri (GET, POST, DELETE) karşılar ve veritabanı katmanıyla konuşur.
3)desktop_app.py	Sunum Katmanı: Kullanıcının verileri listelediği, eklediği ve sildiği terminal arayüzüdür. API üzerinden işlem yapar.
4)main.py	Sistem Kontrolcüsü: API servisini başlatır ve tüm sistemin entegrasyonunu sağlar.


- Kurulum ve Çalıştırma

1. Veritabanı Hazırlığı
Öncelikle PostgreSQL üzerinde aşağıdaki veritabanını ve tabloyu oluşturun: ( Uygulamada kullanılan şifre ve dosya bilgilerini database de düzenlememiz gerekir.)

CREATE DATABASE robotik_db; 

CREATE TABLE veriler (
    id SERIAL PRIMARY KEY,
    isim VARCHAR(100),
    deger INTEGER
);

2.Kurulması Gereken Kütüphaneler

pip install flask
pip install psycopg2
pip install requests

3. Sunucuyu Başlatma

Projenin ana dizininde bir terminal açın ve API servisini başlatın:
python main.py
Bu komut, API'yi 127.0.0.1:5000 adresinde aktif hale getirecektir.

4. Uygulamayı Başlatma

Sunucu çalışırken yeni bir terminal açın ve kullanıcı arayüzünü başlatın:
python desktop_app.py(py desktop_app.py)

