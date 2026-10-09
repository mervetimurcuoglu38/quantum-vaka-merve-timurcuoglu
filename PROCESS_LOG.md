# Süreç Günlüğü

## 2026-10-08 | 3 sa 30 dk
* **Denediğim:** GitHub Private repository oluşturuldu, collaborator davet edildi. Bilgisayara clone alınıp venv ortamı yapılandırıldı, OpenCV ve NumPy yüklendi. Klasör mimarisi (src, data, outputs, docs) kuruldu ve 50 görseli sorunsuz okuyan `src/data_loader.py` yazılıp test edildi.
* **Olmayan:** Windows işletim sisteminde dosya yolları belirtilirken slash (`/`) ve backslash (`\`) ayrımından kaynaklı dizin okuma uyarısı alındı. `os.path.join` yapısı kullanılarak ve okunamayan/resim dışı dosyalar için `None` kontrolü eklenerek sorun çözüldü.
* **Öğrendiğim:** Git commit standartları (chore:, feat:, docs:), venv sanal ortam izolasyonu, .gitignore ile büyük veri filtreleme ve OpenCV cv2.imread ile dizinden veri yükleme mantığı.
* **Sonraki:** T1.2 kapsamındaki HSV renk filtresi ve contour/kare tespiti modülünün (`src/detector.py`) geliştirilmesi.

## 2026-10-09 | 8 sa 00 dk | Seviye 1 (T1.2 - T1.4) Tamamlanması
* **Denediğim:** 
  - **T1.2 (Renk ve Geometri Tespiti):** Kırmızı hedeflerin tespiti için BGR renk alanı yerine ortam ışığı değişimlerine dayanıklı HSV renk alanına geçildi. Kırmızı rengin HSV spektrumunda iki uçta yer alması nedeniyle iki ayrı renk aralığı tanımlanıp `cv2.bitwise_or` ile birleştirildi. Kontur tespiti sonrası `cv2.approxPolyDP` ile 4 köşeli yapılar filtrelendi ve en/boy oranı (0.8 - 1.2) kontrol edilerek kare doğrulandı.
  - **T1.3 (Görselleştirme & Sapma Hesabı):** Kamera merkezi O(w/2, h/2) belirlendi. Hedef merkezi (x, y) hesaplanıp piksel sapması (dx, dy) türetildi. Yeşil sınırlayıcı kutu, kırmızı hedef merkezi, mavi kamera merkezi ve sarı sapma çizgisi çizilerek `outputs/` klasörüne kaydedildi.
  - **T1.4 (Otonom Komut & Loglama):** Sapma miktarlarına ve tolerans sınırına ($\pm20$ px) göre yönelim komutları (`SAGA_KAY`, `SOLA_KAY`, `ILERI_KAY`, `GERI_KAY`, `MERKEZLENDI_YUK_BIRAKILIYOR`) üreten fonksiyon kurgulandı. `src/main.py` üzerinden tüm işlem adımları zaman damgasıyla `mission.log` dosyasına aktarıldı.
* **Karşılaşılan Teknik Engel:**
  - **Işık / Açı Farklılıkları ve Kaçan Kareler:** 50 görselden 27 tanesinde hedef kare başarıyla tespit edildi. Açısal sapması yüksek (perspektif kayması olan) veya gölgede kalan bazı karelerin elendiği görüldü.
  - **Karar Gerekçesi:** Erken aşamada Arka Plan Parazitlerini (False Positive) önlemek adına HSV doygunluk eşikleri ve alan filtresi (`area < 500`) bilinçli olarak katı tutuldu. İlerleyen aşamalarda adaptive thresholding ve tolerans genişletmesi ile bu durumun optimize edilmesi kararlaştırıldı.
* **Öğrendiğim:** BGR vs HSV renk uzayı dönüşümleri, görüntü merkezine göre otonom yönelim mekaniği kurgulama, dosya bazlı zaman damgalı mission log mimarisi.
* **Sonraki:** Seviye 2 (Gelişmiş) hedeflerinin analizi, yanıltıcı hedeflerin elenmesi ve durum makinesi (state machine) tasarımı.