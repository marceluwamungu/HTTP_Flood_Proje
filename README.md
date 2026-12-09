# HTTP FLOOD, RATE LIMITING VE WEB SUNUCUSU GÜVENLİĞİ

## 1. Proje Hakkında

Bu proje, kontrollü HTTP Flood trafiğine karşı Rate Limiting mekanizmasının etkinliğini incelemek amacıyla gerçekleştirilmiştir.

Python ve Flask kullanılarak yerel bir web sunucusu oluşturulmuştur. İki farklı deney senaryosu uygulanmıştır:

- Rate Limiting kapalıyken test.
- Rate Limiting açıkken test.

Deney sonuçları Python, Pandas ve Matplotlib kullanılarak analiz edilmiş, ağ trafiği Wireshark ile incelenmiştir.

**Araştırma Sorusu:**

Rate Limiting mekanizması, kontrollü HTTP Flood trafiği altında web sunucusunun performansını ve erişilebilirliğini ne ölçüde korur?

**Önemli:** Bütün deneyler yalnızca yerel bilgisayarda `127.0.0.1` adresinde gerçekleştirilmiştir. Üçüncü taraf sistemlere trafik gönderilmemiştir.

## 2. Kullanılan Teknolojiler

- Python
- Flask
- Flask-Limiter
- Requests
- Pandas
- Matplotlib
- Psutil
- Wireshark
- PyCharm
- Windows 10

## 3. Sistem Gereksinimleri

Projeyi çalıştırmak için aşağıdaki yazılımlar gereklidir:

1. Python
2. PyCharm veya başka bir Python geliştirme ortamı
3. Wireshark

Gerekli Python kütüphaneleri:

- Flask
- Flask-Limiter
- Requests
- Pandas
- Matplotlib
- Psutil

## 4. Kurulum Adımları

Projeyi PyCharm üzerinde açın.

Terminal bölümünü açarak sanal ortam oluşturun:

```bash
python -m venv .venv
```

Sanal ortamı Windows üzerinde etkinleştirin:

```bash
.venv\Scripts\activate
```

Gerekli kütüphaneleri yükleyin:

```bash
pip install Flask Flask-Limiter requests pandas matplotlib psutil
```

## 5. Web Sunucusunu Çalıştırma

Proje içerisindeki `web_server.py` dosyasını açın.

Terminal üzerinden aşağıdaki komutu çalıştırın:

```bash
python web_server.py
```

Yerel Flask sunucusu aşağıdaki adreste çalışacaktır:

`http://127.0.0.1:5000`

Sunucuyu test etmek için tarayıcıdan bu adresi açın.

Test adresi:

`http://127.0.0.1:5000/test`

## 6. Deneylerin Gerçekleştirilmesi

Projede iki farklı deney gerçekleştirilmiştir.

### Deney 1: Rate Limiting Kapalı

Rate Limiting mekanizması devre dışı bırakılarak deney programı çalıştırılır.

Program 7 HTTP isteği gönderir ve aşağıdaki verileri kaydeder:

- HTTP durum kodları.
- Yanıt süreleri.
- İstek sonuçları.

### Deney 2: Rate Limiting Açık

Flask-Limiter etkinleştirilerek web sunucusu çalıştırılır.

Uygulanan sınır:

**10 saniyede en fazla 5 istek (IP adresine göre).**

Test programı çalıştırılır:

```bash
python test_rate_limit.py
```

Gerçekleştirilen deneyde beklenen sonuç:

- İlk 5 istek: HTTP 200.
- Sonraki 2 istek: HTTP 429.

## 7. Verilerin Analizi

Deney sonuçları CSV dosyalarına kaydedilmiştir.

Önemli dosyalar:

- `no_rate_limit_results.csv`
- `rate_limit_enabled_results.csv`
- `experiment_summary.csv`

Sonuçları analiz etmek için:

```bash
python analyze_results.py
```

Analiz sonucunda aşağıdaki grafikler oluşturulur:

- `request_comparison.png`
- `response_time_comparison.png`

## 8. Wireshark ile Ağ Trafiğinin İncelenmesi

Yerel HTTP trafiği Wireshark kullanılarak yakalanmıştır.

Bu işlem sırasında loopback trafik adaptörü seçilmiştir.

HTTP 429 yanıtlarını görüntülemek için aşağıdaki filtre kullanılır:

```text
http.response.code == 429
```

Ağ yakalama dosyası:

`HTTP_Rate_Limited_Capture.pcapng`

## 9. Deney Sonuçları

Deneylerde elde edilen sonuçlar aşağıdaki tabloda gösterilmiştir:

| Ölçüm | Rate Limiting Kapalı | Rate Limiting Açık |
|---|---:|---:|
| Toplam istek | 7 | 7 |
| Kabul edilen istek | 7 | 5 |
| Reddedilen istek | 0 | 2 |
| Reddedilme oranı | %0 | %28,57 |
| Kabul edilen isteklerin ortalama yanıt süresi | 67,913 ms | 58,363 ms |

Sonuçlar, Rate Limiting mekanizmasının belirlenen istek sınırını aşan talepleri reddedebildiğini göstermektedir.

Bu küçük ölçekli deney, büyük çaplı veya dağıtık DDoS saldırılarına karşı korumayı kanıtlamamaktadır.

## 10. Projenin Sınırlamaları

- Her yapılandırmada yalnızca 7 istek test edilmiştir.
- Deney yerel Flask geliştirme sunucusunda gerçekleştirilmiştir.
- Yüksek trafik altında CPU ve bellek performansı ölçülmemiştir.
- Deney gerçek bir dağıtık DDoS saldırısını temsil etmemektedir.

## 11. Sonuç

Bu projede Flask-Limiter kullanılarak belirlenen istek sınırının uygulanabildiği gösterilmiştir.

Rate Limiting etkinleştirildiğinde 5 istek kabul edilmiş, 2 istek HTTP 429 yanıtıyla reddedilmiştir.

Wireshark incelemesiyle HTTP 429 yanıtları ağ trafiğinde doğrulanmıştır.

Bu çalışma, web sunucusu güvenliğinde Rate Limiting mekanizmasının kullanımını gösteren küçük ölçekli uygulamalı bir deneydir.

---

**Proje Hazırlayan:** Marcel Uwamungu  
**İstanbul Esenyurt Üniversitesi**