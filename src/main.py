import os
from datetime import datetime
import cv2
from data_loader import load_images_from_folder
from detector import detect_red_squares


def write_log(log_file, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {message}\n"
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(log_entry)


def main():
    log_file = "mission.log"

    with open(log_file, "w", encoding="utf-8") as f:
        f.write("=== MISSION LOG (GÖREV SÜRECİ VE DURUM MAKİNESİ KAYDI) ===\n")

    write_log(
        log_file, "Seviye 2 otonom görev ve durum makinesi başlatıldı."
    )

    images = load_images_from_folder("data")
    if not images:
        write_log(log_file, "HATA: 'data' klasöründe görsel bulunamadı!")
        print("[HATA] Görseller yüklenemedi.")
        return

    write_log(log_file, f"Toplam {len(images)} adet görsel yüklendi.")

    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)

    total_detections = 0

    for filename, img in images:
        processed_img, detections, state = detect_red_squares(img)
        count = len(detections)
        total_detections += count

        if count > 0:
            for det in detections:
                dx, dy = det["offset"]
                cmd = det["command"]
                st = det["state"]
                write_log(
                    log_file,
                    f"Görsel: {filename} | Durum: {st} | Sapma: (dx={dx}, dy={dy}) | {cmd}",
                )
        else:
            write_log(
                log_file,
                f"Görsel: {filename} | Durum: SEARCHING | Hedef bulunamadı.",
            )

        save_path = os.path.join(output_dir, f"result_{filename}")
        cv2.imwrite(save_path, processed_img)

    write_log(
        log_file,
        f"Görev tamamlandı. Toplam tespit edilen geçerli hedef sayısı: {total_detections}",
    )
    print(
        f"[BAŞARILI] T2.1 ve T2.2 tamamlandı. Toplam {total_detections} geçerli hedef için durum makinesi çalıştırıldı."
    )
    print(f"[BİLGİ] Loglar '{log_file}' dosyasına yazıldı.")


if __name__ == "__main__":
    main()