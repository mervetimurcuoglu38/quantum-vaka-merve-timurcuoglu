# quantum-vaka-merve-timurcuoglu

# Otonom İHA Hedef Takip ve Yük Bırakma Sistemi

## 1. Özet
Bu projenin amacı, otonom İHA kameralarından alınan görüntüler üzerinde gerçek zamanlı kırmızı kare hedef tespiti yapmak, piksel bazlı sapma miktarlarını (dx, dy) hesaplamak, yanıltıcı nesneleri (mavi kutular, bozuk şekiller vb.) eleyerek otonom yönelim ve yük bırakma kararı üretmektir.

Proje kapsamı Seviye 1 ,Seviye 2 (Gelişmiş) ve isteğe bağlı **T+ (Sayısal Performans Doğrulama)** seviyesinde başarıyla tamamlanmıştır. Çalışma; belirlenen tüm isterlerin (multi-stage filtreleme, durum makinesi, otonom bırakma kararı, sayısal performans doğrulaması ve dökümantasyon) eksiksiz karşılanması nedeniyle bu noktada tamamlanmıştır.



## 2. Kurulum ve Çalıştırma

### Depoyu İndirme ve Sanal Ortam
```bash
# Depoyu klonlayın ve proje dizinine geçin
git clone <repo_url>
cd quantum-vaka-merve-timurcuoglu

# Python sanal ortamını oluşturun ve aktifleştirin (Windows / Git Bash)
python -m venv venv
source venv/Scripts/activate

# Bağımlılıkları yükleyin
pip install -r requirements.txt

## Veri Setinin Yerleştirilmesi ve Çalıştırma
1.Verilen ZIP dosyasını kök dizinde bulunan data/ klasörünün içine çıkarın (Görseller data/ altında olmalıdır).

2.Ana programı çalıştırın:
python src/main.py

3.(İsteğe Bağlı) T+ Performans Ölçüm ve Sayısal Raporlama modülünü çalıştırın:
python src/evaluate.py
```
## 3. Tasarım ve Kararlar
Modüller
src/data_loader.py: data/ klasöründeki görselleri okur.

src/detector.py: Renk filtreleme, 4 aşamalı doğrulama filtresi (T2.1), sapma hesabı ve durum makinesi (T2.2) mantığını yürütür.

src/main.py: İşlem akışını yönetir, çıktıları outputs/ klasörüne kaydeder ve mission.log üretir.

src/evaluate.py: T+ performans ölçüm modülüdür.
```mermaid
stateDiagram-v2
Durum Diyagramı
    [*] --> SEARCHING: Görev Başlangıcı
    SEARCHING --> TRACKING: Kırmızı Kare Bulundu
    SEARCHING --> SEARCHING: Hedef Yok
    TRACKING --> RELEASE_READY: Sapma Tolerans Sınırında (|dx|, |dy| <= 20px)
    TRACKING --> SEARCHING: Hedef Kayboldu
    RELEASE_READY --> [*]: Yük Bırakıldı / Görev Tamamlandı
 ![Durum Diyagramı](docs/durum_diyagrami.png)

    Mühendislik Soruları Yanıtları (Soru A - C)
    Soru A (Yanlış Pozitifler): Sahadaki kırmızı araç veya çatı gibi yanıltıcı nesneleri elemek için 4 Aşamalı Doğrulama (Multi-Stage Contour Validation) geliştirilmiştir:Çift Maskeli HSV Filtresi: Kırmızı tonlar (H: 0-10, 160-180, S: 70-255, V: 70-255) seçilir.Alan Filtresi: 300 px altındaki gürültüler elenir.Köşe Tespiti (approxPolyDP): Yalnızca tam 4 köşeli poligonlar kabul edilir.Kare & Doluluk Testi (Aspect Ratio & Solidity): En/boy oranı (0.75 \le w/h \le 1.25) ve doluluk oranı ({Solidity}>= 0.7) sınırı koyularak mavi kutular ve bozuk şekiller elenir.
    Soru B (Hedef Kaybı): Sarsıntı veya dönüş anında hedef kadrajdan çıkarsa sistem SEARCHING moduna geçmeden önce arabellekte (buffer) son bilinen yönelimi muhafaza eder. Eşik süre boyunca hedef tekrar bulunamazsa geniş açılı tarama moduna döner.
    Soru C (Tolerans ve Merkezleme): Kamera merkezi O(w/2, h/2) ile hedef merkezi arasındaki sapma (dx, dy) hesaplanır. Rüzgâr ve titreşimler göz önüne alınarak +-20tolerans penceresi belirlenmiştir . Hedef bu pencereye girdiğinde otonom KOMUT: MERKEZLENDI_YUK_BIRAKILIYOR kararı verilir.

    Varsayımlar
1.İHA kamerasının dikey açıyla zemini gördüğü varsayılmıştır.

2.Hedefin düz bir zeminde kırmızı renkli tek bir kare olduğu kabul edilmiştir.

## 4. Sistem ve Araştırma
Donanım ve Veri Akış Blok Diyagramı (Soru D)
Görev bilgisayarı ile uçuş kontrolcüsü arasındaki haberleşme ve veri akışı aşağıda gösterilmiştir:

Haberleşme Protokolü: Görev bilgisayarı (Jetson/Raspberry Pi) ile Uçuş Kontrolcüsü (Pixhawk/PX4) arasındaki iletişim MAVLink protokolü üzerinden UART (Serial) hattı ile iletilir. Sapma verileri SET_POSITION_TARGET_LOCAL_NED MAVLink mesajlarıyla iletilmektedir.
![Blok Diyagramı](docs/blok_diyagrami.png)

Araştırma Metni:
Derin Öğrenme (YOLOv8 / YOLOv11):Doğruluk ve esnekliği yüksektir,karmaşık nesne ve ışık değişimlerinde başarılıdır.Hesaplama Yükü yüksektir güçlü GPU gerektirir.Veri İhtiyacı yüksektir binlerce etiketli veri seti ve eğitim gerektirir.Gecikme 15-50 ms.
Geleneksel Görüntü İşleme (OpenCV - HSV/Contour):Doğruluk ve esnekliği orta yüksek derecededir,belirli renk ve geometride mükemmeldir.Hesaplama Yükü çok düşüktür.Veri İhtiyacı eğitim gerekmez sıfır veri setiyle çalışır.Gecikme 10.12ms.

Seçim ve Gerekçe
Bu görevde hedef belirgin bir renk (kırmızı) ve geometriye (kare) sahip olduğu için Geleneksel Görüntü İşleme (OpenCV HSV + Multi-Stage Contour) yöntemi seçilmiştir. Derin öğrenme modelleri (YOLO) yüksek GPU gücü ve etiketli veri gerektirirken, geliştirdiğimiz kural tabanlı OpenCV algoritması Raspberry Pi / Jetson gibi kartlarda 10.12 ms işleme süresi ve 98.8 FPS ile donanımı yormadan sıfır gecikmeyle çalışmaktadır.

Akademik & Teknik Kaynaklar
Redmon, J., et al. "You Only Look Once: Unified, Real-Time Object Detection." IEEE CVPR, 2016. DOI: 10.1109/CVPR.2016.91

OpenCV Documentation. "Structural Analysis and Shape Descriptors." OpenCV Docs

MAVLink Developer Guide. "MAVLink Protocol for Companion Computers." MAVLink Guide


## 5. Yapay Zekâ Kullanım Beyanı

| Dosya / aşama | Araç | Ne için kullandım | Çıktıyı nasıl doğruladım |
| :--- | :--- | :--- | :--- |
| **Kurulum & Mimarisi** | Gemini | Proje dizin yapısı (`src/`, `docs/`, `outputs/`) ve Git Bash `venv` ortam komutlarını almak | Terminalde sanal ortamı kurup `data_loader.py` ile 50 görseli sorunsuz okuyarak doğruladım. |
| **Görüntü İşleme & Kodlama** | Gemini | `detector.py` içindeki HSV renk filtresi, kontur bulma, dx, dy sapma hesabı ve T2.1 multi-stage geometri doğrulama kodlarını yazdırmak | Üretilen kodları VS Code'a aktarıp `outputs/` klasöründeki çıktı görsellerinde hedefin doğru tespit edildiğini kontrol ettim. |
| **State Machine & Loglama** | Gemini | `main.py` ve `detector.py` modüllerine otonom durum makinesi (`SEARCHING`, `TRACKING`, `RELEASE_READY`) ve zaman damgalı loglama yapısını entegre ettirmek | `outputs/mission.log` dosyasını açıp durum geçişlerinin ve komutların zaman damgasıyla doğru yazıldığını doğruladım. |
| **T+ Performans Ölçümü** | Gemini | `evaluate.py` performans ve FPS ölçüm betiğini yazdırmak | Betiği çalıştırıp 98.8 FPS ve 10.12 ms/kare sayısal çıktılarını terminalde elde ederek doğruladım. |

* **Yapay zekânın yanıldığı ya da sizi yanlış yönlendirdiği bir an ve bunu nasıl fark ettiğiniz:**
  Seviye 2 geometri filtresi (`is_valid_red_square`) geliştirilirken yapay zekâ ilk başta aşırı katı HSV doygunluk (0,100) ve solidity (0.8) eşik değerlerine sahip bir kod önerdi. Bu kodu çalıştırdığımda hedef tespit sayısı 27'den 13'e düştü. `outputs/` klasöründeki işlenmiş görselleri manuel olarak incelediğimde, ağaç gölgesinde kalan ve açısı kaymış geçerli kırmızı karelerin elendiğini fark ettim. Yapay zekanın önerdiği parametreleri(0,70) ve solidity(0.7) olarak esnetip kodu tekrar çalıştırarak 27 hedefin tamamını yakalamayı başardım.

* **Hangi kısmı yapay zekâ olmadan da yapabilirdiniz, hangisini yapamazdınız?**
  Proje klasör yapısını oluşturma, test görsellerini inceleme, parametre sınırlarını tespit etme, algoritmik hataları görsel çıktılardan takip edip düzeltme ve temel Python mantığını yapay zekâ olmadan da yapabilirdim. Ancak OpenCV görüntü işleme matris işlemlerini, multi-stage kontur doğrulama matematiğini (`approxPolyDP`, `solidity`), ve MAVLink protokol detaylarını sıfırdan kodlama sürecini yapay zekâ asistanlığı olmadan bu kadar kısa sürede ve eksiksiz tamamlayamazdım.

 ### 6. Öz Değerlendirme
Zorlanılan Yer ve Nasıl Aşıldığı: En çok zorlandığım yer, yanıltıcı mavi kareleri elerken gölgede kalan veya açısı kaymış kırmızı karelerin kaçırılması (False Negative) dengesini kurmaktı. outputs/ klasöründeki işlenmiş görselleri tek tek analiz edip solidity ve HSV doygunluk sınırlarını kademeli olarak optimize ederek aşmayı başardım.İlk başta OpenCV nin nasıl kullanıldığı conturların ne olduğu filtreleri nasıl,neye göre bulduğumuzu anlama aşamasında ,log yazma aşamasında zorlandım bu kısımlarda biraz daha öğrenmem gerekti 

Daha Fazla Vakit Olsaydı Ne Eklenirdi?
Gazebo simülasyon ortamına MAVLink ile bağlanıp sanal bir İHA üzerinde canlı uçuş testi eklenirdi.

Toplam Harcanan Süre:27 saat
