import cv2
import numpy as np


def detect_red_squares(image):
    """Görsel üzerindeki kırmızı renkli kare yapıları tespit eder, kamera

    merkezine göre sapmayı (dx, dy) hesaplar (T1.2) ve görsel üzerine çizerek
    outputs klasörüne kaydetmeye hazırlar (T1.3).
    """
    output_img = image.copy()
    img_h, img_w = image.shape[:2]

    # Kamera merkezi (Görselin tam ortası)
    cam_center_x = img_w // 2
    cam_center_y = img_h // 2

    # T1.3: Kamera merkezini görsel üzerine çiz (Mavi Renk Artı İkonu)
    cv2.drawMarker(
        output_img,
        (cam_center_x, cam_center_y),
        (255, 0, 0),
        cv2.MARKER_CROSS,
        20,
        2,
    )
    cv2.putText(
        output_img,
        "Kamera Merkezi",
        (cam_center_x + 10, cam_center_y - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (255, 0, 0),
        1,
    )

    # HSV renk dönüşümü ve kırmızı maskesi
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    lower_red1 = np.array([0, 100, 100])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([160, 100, 100])
    upper_red2 = np.array([180, 255, 255])

    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    mask = cv2.bitwise_or(mask1, mask2)
    blurred = cv2.GaussianBlur(mask, (5, 5), 0)

    contours, _ = cv2.findContours(
        blurred, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    detection_count = 0

    for cnt in contours:
        if cv2.contourArea(cnt) < 500:
            continue

        peri = cv2.arcLength(cnt, True)
        approx = cv2.approxPolyDP(cnt, 0.04 * peri, True)

        # Köşe sayısı 4 ise (Dörtgen)
        if len(approx) == 4:
            x, y, w, h = cv2.boundingRect(approx)
            aspect_ratio = float(w) / h

            # En/Boy oranı kareye yakınsa
            if 0.8 <= aspect_ratio <= 1.2:
                detection_count += 1

                # T1.2: Hedef merkezi ve piksel sapması (dx, dy)
                target_x = x + (w // 2)
                target_y = y + (h // 2)
                dx = target_x - cam_center_x
                dy = target_y - cam_center_y

                # T1.3: Sınırlayıcı Kutuyu Çiz (Yeşil Kare)
                cv2.rectangle(
                    output_img, (x, y), (x + w, y + h), (0, 255, 0), 2
                )

                # T1.3: Hedef Merkezini Çiz (Kırmızı Nokta)
                cv2.circle(
                    output_img, (target_x, target_y), 5, (0, 0, 255), -1
                )

                # T1.3: Kamera merkezi ile hedef merkezini birleştiren çizgi (Sarı)
                cv2.line(
                    output_img,
                    (cam_center_x, cam_center_y),
                    (target_x, target_y),
                    (0, 255, 255),
                    1,
                )

                # T1.3: Bilgileri resim üzerine yaz
                cv2.putText(
                    output_img,
                    f"Kare ({target_x},{target_y})",
                    (x, y - 25),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.4,
                    (0, 255, 0),
                    1,
                )
                cv2.putText(
                    output_img,
                    f"dx:{dx} dy:{dy}",
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.4,
                    (0, 255, 255),
                    1,
                )

    return output_img, detection_count