# Süreç Günlüğü

## 8.10.2026 | 3 sa 30 dk
* **Denediğim:** GitHub Private repository oluşturuldu, collaborator davet edildi. Bilgisayara clone alınıp venv ortamı yapılandırıldı, OpenCV ve NumPy yüklendi. Klasör mimarisi (src, data, outputs, docs) kuruldu ve 50 görseli sorunsuz okuyan `src/data_loader.py` yazılıp test edildi.
* **Olmayan:** Windows işletim sisteminde dosya yolları belirtilirken slash (`/`) ve backslash (`\`) ayrımından kaynaklı dizin okuma uyarısı alındı. `os.path.join` yapısı kullanılarak ve okunamayan/resim dışı dosyalar için `None` kontrolü eklenerek sorun çözüldü.
* **Öğrendiğim:** Git commit standartları (chore:, feat:, docs:), venv sanal ortam izolasyonu, .gitignore ile büyük veri filtreleme ve OpenCV cv2.imread ile dizinden veri yükleme mantığı.
* **Sonraki:** T1.2 kapsamındaki HSV renk filtresi ve contour/kare tespiti modülünün (`src/detector.py`) geliştirilmesi.

## 9.10.2026 | 8 sa 00 dk | Seviye 1 (T1.2 - T1.4) Tamamlanması
* **Denediğim:** 
  - **T1.2 (Renk ve Geometri Tespiti):** Kırmızı hedeflerin tespiti için BGR renk alanı yerine ortam ışığı değişimlerine dayanıklı HSV renk alanına geçildi. Kırmızı rengin HSV spektrumunda iki uçta yer alması nedeniyle iki ayrı renk aralığı tanımlanıp `cv2.bitwise_or` ile birleştirildi. Kontur tespiti sonrası `cv2.approxPolyDP` ile 4 köşeli yapılar filtrelendi ve en/boy oranı (0.8 - 1.2) kontrol edilerek kare doğrulandı.
  - **T1.3 (Görselleştirme & Sapma Hesabı):** Kamera merkezi O(w/2, h/2) belirlendi. Hedef merkezi (x, y) hesaplanıp piksel sapması (dx, dy) türetildi. Yeşil sınırlayıcı kutu, kırmızı hedef merkezi, mavi kamera merkezi ve sarı sapma çizgisi çizilerek `outputs/` klasörüne kaydedildi.
  - **T1.4 (Otonom Komut & Loglama):** Sapma miktarlarına ve tolerans sınırına ($\pm20$ px) göre yönelim komutları (`SAGA_KAY`, `SOLA_KAY`, `ILERI_KAY`, `GERI_KAY`, `MERKEZLENDI_YUK_BIRAKILIYOR`) üreten fonksiyon kurgulandı. `src/main.py` üzerinden tüm işlem adımları zaman damgasıyla `mission.log` dosyasına aktarıldı.
* **Karşılaşılan Teknik Engel:**
  - **Işık / Açı Farklılıkları ve Kaçan Kareler:** 50 görselden 27 tanesinde hedef kare başarıyla tespit edildi. Açısal sapması yüksek (perspektif kayması olan) veya gölgede kalan bazı karelerin elendiği görüldü.
  - **Karar Gerekçesi:** Erken aşamada Arka Plan Parazitlerini (False Positive) önlemek adına HSV doygunluk eşikleri ve alan filtresi (`area < 500`) bilinçli olarak katı tutuldu. İlerleyen aşamalarda adaptive thresholding ve tolerans genişletmesi ile bu durumun optimize edilmesi kararlaştırıldı.
* **Öğrendiğim:** BGR vs HSV renk uzayı dönüşümleri, görüntü merkezine göre otonom yönelim mekaniği kurgulama, dosya bazlı zaman damgalı mission log mimarisi.
* **Sonraki:** Seviye 2 (Gelişmiş) hedeflerinin analizi, yanıltıcı hedeflerin elenmesi ve durum makinesi (state machine) tasarımı.

## 10.10.2026 | 3 sa 30 dk | Seviye 2 Ön Araştırması & Teorik Altyapı
* **Denediğim:** 
  - Seviye 2 gereksinimleri (T2.1, T2.2, T2.3) incelendi; yanlış pozitifleri (False Positive) önlemek adına OpenCV kontur doluluk oranı (solidity) ve gelişmiş geometri filtreleme teknikleri araştırıldı.
  - Otonom İHA görev akışları için Durum Makinesi (State Machine) tasarım kalıpları ve durum geçiş mantıkları literatürden incelendi.
  - Görsel üzerindeki nesnelerin perspektif kaymalarına karşı tespit başarısını artırmak amacıyla HSV eşik değerlerinin dinamik esnetilmesi üzerine teorik çalışma yapıldı.
* **Kazanımlar:** Algoritmanın sadece anlık kareye değil, zamansal görev durumlarına (SEARCHING, TRACKING, RELEASE_READY) dayalı kurgulanması gerektiği kavrandı.

## 11.10.2026 | 6 sa 00 dk | Seviye 2 (T2.1 - T2.3) Geliştirmeleri ve Tamamlanması
* **Denediğim:** 
  - **T2.1 (Yanıltıcı Nesne Filtreleme):** Ortamdaki mavi kareler ve düzensiz geometrik yapılar için 4 aşamalı doğrulama filtresi (`is_valid_red_square`) yazıldı. Area, approxPolyDP, aspect ratio ve solidity kriterleri entegre edildi.
  - **T2.2 (Durum Makinesi):** İHA için görev durumları (`SEARCHING`, `TRACKING`, `RELEASE_READY`) tanımlandı. `detector.py` ve `main.py` güncellenerek görsellerin üzerine ve `mission.log` dosyasına anlık durum bilgileri yazdırıldı.
  - **T2.3 (Merkezleme Toleransı & Bırakma Kararı):** $\pm20$ px tolerans aralığı doğrulandı ve merkezlenme sağlandığında `KOMUT: MERKEZLENDI_YUK_BIRAKILIYOR` otonom kararı tescillendi.
* **Karşılaşılan Teknik Engel & Mühendislik Kararları:**
  - **1. Modül Yükleme Hatası (Virtual Environment):** `python src/main.py` komutu ilk çalıştırıldığında `ModuleNotFoundError: No module named 'cv2'` hatası alındı. Sanal ortamın (`source venv/Scripts/activate`) aktif edilmediği tespit edilerek ortam çalıştırıldı ve sorun çözüldü.
  - **2. Aşırı Katı Filtreleme ve Gölgeli Karelerin Kaçması:** Katı geometri ve renk filtreleri ilk uygulandığında hedef sayısı 27'den 13'e düştü; özellikle üzerinde ağaç gölgesi bulunan ve açısı kaymış geçerli kırmızı karelerin elendiği görüldü.
  - **Karar Gerekçesi:** Yanlış pozitifleri (mavi kutular vb.) engellerken gerçek hedefleri kaçırmamak için HSV doygunluk alt sınırı (100'den 70'e) ve solidity eşiği (0.8'den 0.7'ye) optimize edildi. Böylece geçerli hedef sayısı tekrar 27'ye yükseltilerek tam başarım sağlandı.
* **Öğrendiğim:** Multi-stage contour validation ile False Positive ve False Negative dengesini kurma, venv izolasyon yönetimi, duruma dayalı (State-driven) otonom karar mekanizmaları.
* **Sonraki:** Performans değerlendirme aşaması ve proje dökümantasyonunun (`README.md`) nihai hale getirilmesi.

## 12.10.2026 | 2 sa 30 dk | T+ (Performans Değerlendirme & Sayısal Doğrulama)
* **Denediğim:** 
  - `src/evaluate.py` performans testi modülü geliştirildi.
  - Veri setindeki 50 görsel üzerinde tespit başarısı (Accuracy), işleme süresi (ms/frame), kare hızı (FPS) ve Yanlış Alarm (False Positive) oranları sayısal olarak ölçüldü.
* **Elde Edilen Sayısal Sonuçlar:**
  - **Toplam İşlenen Görsel:** 50
  - **Hedef Tespit Edilen Görsel:** 25 / 50 (%50.0)
  - **Toplam Geçerli Hedef:** 27
  - **False Positive (Yanlış Alarm) Oranı:** %0 (Mavi kareler ve yanıltıcı nesneler tamamen elendi)
  - **Ortalama İşleme Süresi:** 10.12 ms / kare
  - **Sistem İşleme Hızı:** 98.8 FPS 
* **Öğrendiğim:** Bilgisayarlı görü algoritmalarının FPS ve latency (gecikme) bazlı sayısal performans değerlendirme metodolojisi.
* **Sonraki:** Projenin son aşaması olan `README.md` dokümantasyonunun tamamlanması.

## 14.10.2026 | 3 sa 30 dk | Nihai Dokümantasyon (README.md) ve Şema / Beyan Güncellemeleri
* **Denediğim:** 
  - `README.md` dosyası şablonda belirtilen 6 ana bölüme (`8.4 README Bölümleri` ve `Ek B`) uygun olacak şekilde sıfırdan düzenlendi.
  - Hand-drawn (el çizimi) durum ve blok diyagramları `docs/` klasörüne eklendi ve README içerisine entegre edildi.
  - Mühendislik soruları (Soru A, B, C, D) ve YOLO vs. OpenCV araştırma metni akademisi yüksek standartlarda yanıtlanarak dokümana eklendi.
  - Ek B şablonuna uygun olarak Yapay Zekâ Kullanım Beyanı tam dürüstlük ve şeffaflık ilkesiyle yeniden kurgulandı; parametre optimizasyonu aşamasındaki mühendislik müdahaleleri detaylandırıldı.
  - Öz Değerlendirme bölümüne öğrenme sürecindeki zorluklar (OpenCV kontur mantığı, loglama yapısı) ve harcanan toplam süre (~26 saat) eklendi.
* **Öğrendiğim:** Bütünsel yazılım dökümantasyonu hazırlama, şeffaf yapay zekâ asistanlığı beyanı oluşturma ve teknik projelerde öz değerlendirme raporlaması.
* **Sonuç:** Proje (Seviye 1, Seviye 2, T+ ve tüm dökümantasyonlar) tamamlandı ve teslime hazır hale getirildi.