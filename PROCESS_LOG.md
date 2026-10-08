# Süreç Günlüğü

## 2026-10-08 | 3 sa 30 dk
* **Denediğim:** GitHub Private repository oluşturuldu, collaborator davet edildi. Bilgisayara clone alınıp venv ortamı yapılandırıldı, OpenCV ve NumPy yüklendi. Klasör mimarisi (src, data, outputs, docs) kuruldu ve 50 görseli sorunsuz okuyan `src/data_loader.py` yazılıp test edildi.
* **Olmayan:** Windows işletim sisteminde dosya yolları belirtilirken slash (`/`) ve backslash (`\`) ayrımından kaynaklı dizin okuma uyarısı alındı. `os.path.join` yapısı kullanılarak ve okunamayan/resim dışı dosyalar için `None` kontrolü eklenerek sorun çözüldü.
* **Öğrendiğim:** Git commit standartları (chore:, feat:, docs:), venv sanal ortam izolasyonu, .gitignore ile büyük veri filtreleme ve OpenCV cv2.imread ile dizinden veri yükleme mantığı.
* **Sonraki:** T1.2 kapsamındaki HSV renk filtresi ve contour/kare tespiti modülünün (`src/detector.py`) geliştirilmesi.