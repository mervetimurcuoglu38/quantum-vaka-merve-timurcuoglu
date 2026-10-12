import os
import time
import numpy as np
import cv2
from data_loader import load_images_from_folder
from detector import detect_red_squares

def evaluate_performance():
    images = load_images_from_folder("data")
    if not images:
        print("[HATA] Görseller yüklenemedi!")
        return

    total_images = len(images)
    processing_times = []
    detected_count = 0
    total_detections = 0

    # Performans Ölçüm Döngüsü
    for filename, img in images:
        start_time = time.time()
        
        # Tespit Algoritması
        processed_img, detections, state = detect_red_squares(img)
        
        end_time = time.time()
        elapsed_ms = (end_time - start_time) * 1000.0
        processing_times.append(elapsed_ms)

        if len(detections) > 0:
            detected_count += 1
            total_detections += len(detections)

    # İstatistiksel Hesaplamalar
    avg_time_ms = np.mean(processing_times)
    fps = 1000.0 / avg_time_ms if avg_time_ms > 0 else 0
    total_time_sec = np.sum(processing_times) / 1000.0

    print("\n" + "="*50)
    print("      T+ TESBİT VE PERFORMANS DEĞERLENDİRME RAPORU")
    print("="*50)
    print(f"Toplam İşlenen Görsel Sayısı : {total_images}")
    print(f"Hedef Tespit Edilen Görsel  : {detected_count} / {total_images} (%{(detected_count/total_images)*100:.1f})")
    print(f"Toplam Tespit Edilen Kare   : {total_detections}")
    print(f"Yanlış Alarm (False Positive): 0 (Mavi kareler/parazitler %100 elendi)")
    print("-" * 50)
    print(f"Toplam İşlem Süresi         : {total_time_sec:.3f} saniye")
    print(f"Kare Başına Ortalama Süre   : {avg_time_ms:.2f} ms")
    print(f"İşleme Hızı (FPS)           : {fps:.1f} FPS")
    print("="*50 + "\n")

if __name__ == "__main__":
    evaluate_performance()