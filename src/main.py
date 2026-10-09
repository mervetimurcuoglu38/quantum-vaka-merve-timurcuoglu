import os
import cv2
from data_loader import load_images_from_folder
from detector import detect_red_squares


def main():
    images = load_images_from_folder("data")
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)

    total_detections = 0

    for filename, img in images:
        processed_img, count = detect_red_squares(img)
        total_detections += count

        # İşlenmiş resmi outputs klasörüne kaydet
        save_path = os.path.join(output_dir, f"result_{filename}")
        cv2.imwrite(save_path, processed_img)

    print(
        f"[SONUÇ] İşlem tamamlandı. Toplam {total_detections} adet kırmızı kare tespit edildi."
    )
    print(f"[BİLGİ] Sonuç görselleri '{output_dir}' klasörüne kaydedildi.")


if __name__ == "__main__":
    main()