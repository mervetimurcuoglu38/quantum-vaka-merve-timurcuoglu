import cv2
import numpy as np

# T2.2: İHA Görev Durumları (State Machine)
STATE_SEARCHING = "SEARCHING"
STATE_TRACKING = "TRACKING"
STATE_RELEASE_READY = "RELEASE_READY"


def generate_command(dx, dy, tolerance=20):
    """T1.4 & T2.3: Sapmaya göre yönelim komutu ve görev durumu üretir."""
    if abs(dx) <= tolerance and abs(dy) <= tolerance:
        return "KOMUT: MERKEZLENDI_YUK_BIRAKILIYOR", STATE_RELEASE_READY

    cmds = []
    if dx > tolerance:
        cmds.append("SAGA_KAY")
    elif dx < -tolerance:
        cmds.append("SOLA_KAY")

    if dy > tolerance:
        cmds.append("GERI_KAY")
    elif dy < -tolerance:
        cmds.append("ILERI_KAY")

    return f"KOMUT: {'_'.join(cmds)}", STATE_TRACKING


def is_valid_red_square(cnt):
    """T2.1: Yanıltıcı nesneleri elemek için 4 aşamalı geometri doğrulaması."""
    area = cv2.contourArea(cnt)
    if area < 300:
        return False, None

    peri = cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, 0.03 * peri, True)

    if len(approx) != 4:
        return False, None

    x, y, w, h = cv2.boundingRect(approx)
    aspect_ratio = float(w) / h
    if not (0.75 <= aspect_ratio <= 1.25):
        return False, None

    rect_area = w * h
    solidity = float(area) / rect_area
    if solidity < 0.7:
        return False, None

    return True, (x, y, w, h)


def detect_red_squares(image):
    """T2.1 & T2.2: Tespit, sapma hesabı, durum makinesi ve görselleştirme."""
    output_img = image.copy()
    img_h, img_w = image.shape[:2]

    cam_center_x = img_w // 2
    cam_center_y = img_h // 2

    # Kamera Merkezi Çizimi (Mavi Artı)
    cv2.drawMarker(
        output_img,
        (cam_center_x, cam_center_y),
        (255, 0, 0),
        cv2.MARKER_CROSS,
        20,
        2,
    )

    # HSV Renk Uzayı ve Maskeleme
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    lower_red1 = np.array([0, 70, 70])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([160, 70, 70])
    upper_red2 = np.array([180, 255, 255])

    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    mask = cv2.bitwise_or(mask1, mask2)
    blurred = cv2.GaussianBlur(mask, (5, 5), 0)

    contours, _ = cv2.findContours(
        blurred, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    detections = []
    current_state = STATE_SEARCHING

    for cnt in contours:
        is_square, bbox = is_valid_red_square(cnt)
        if not is_square:
            continue

        x, y, w, h = bbox
        target_x = x + (w // 2)
        target_y = y + (h // 2)

        dx = target_x - cam_center_x
        dy = target_y - cam_center_y

        command, current_state = generate_command(dx, dy)

        detections.append(
            {
                "center": (target_x, target_y),
                "offset": (dx, dy),
                "command": command,
                "state": current_state,
            }
        )

        # Çizimler
        cv2.rectangle(output_img, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.circle(output_img, (target_x, target_y), 5, (0, 0, 255), -1)
        cv2.line(
            output_img,
            (cam_center_x, cam_center_y),
            (target_x, target_y),
            (0, 255, 255),
            1,
        )

        # Görsel Üzerine Durum ve Sapma Bilgisi Yazma
        cv2.putText(
            output_img,
            f"STATE: {current_state} | dx:{dx} dy:{dy}",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.4,
            (0, 255, 255),
            1,
        )

    if not detections:
        current_state = STATE_SEARCHING

    return output_img, detections, current_state