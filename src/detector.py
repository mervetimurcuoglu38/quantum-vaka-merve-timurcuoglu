import cv2
import numpy as np


def detect_red_squares(image):
    """Görsel üzerindeki kırmızı renkli kare yapıları tespit eder.

    Args:
        image (numpy.ndarray): BGR formatında girdi görseli.

    Returns:
        tuple: (işlenmiş_görsel, tespit_sayısı)
    """
    output_img = image.copy()

    # 1. BGR'den HSV renk uzayına dönüşüm
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # 2. Kırmızı renk için HSV aralıkları (Kırmızı renk HSV'de iki uçta yer alır)
    lower_red1 = np.array([0, 100, 100])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([160, 100, 100])
    upper_red2 = np.array([180, 255, 255])

    # İki kırmızı maskesini birleştir
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    mask = cv2.bitwise_or(mask1, mask2)

    # Parazitleri azaltmak için yumuşatma
    blurred = cv2.GaussianBlur(mask, (5, 5), 0)

    # 3. Konturları (dış hatları) bul
    contours, _ = cv2.findContours(
        blurred, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    detection_count = 0

    for cnt in contours:
        area = cv2.contourArea(cnt)
        # Çok küçük parazit nesneleri ele
        if area < 500:
            continue

        # Geometrik köşe yaklaşımı (approxPolyDP)
        peri = cv2.arcLength(cnt, True)
        approx = cv2.approxPolyDP(cnt, 0.04 * peri, True)

        # Köşe sayısı 4 ise Dörtgendir
        if len(approx) == 4:
            x, y, w, h = cv2.boundingRect(approx)
            aspect_ratio = float(w) / h

            # En/Boy oranı 0.8 ile 1.2 arasındaysa Kare kabul et
            if 0.8 <= aspect_ratio <= 1.2:
                detection_count += 1

                # Çerçeve çiz (Yeşil renk, 3px kalınlık)
                cv2.rectangle(output_img, (x, y), (x + w, y + h), (0, 255, 0), 3)

                # Merkez koordinatını hesapla ve nokta koy
                center_x = x + (w // 2)
                center_y = y + (h // 2)
                cv2.circle(output_img, (center_x, center_y), 5, (255, 0, 0), -1)

                # Etiket yaz
                cv2.putText(
                    output_img,
                    f"Kirmizi Kare ({center_x},{center_y})",
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 255, 0),
                    2,
                )

    return output_img, detection_count