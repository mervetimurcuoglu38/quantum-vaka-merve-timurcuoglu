import os
import cv2


def load_images_from_folder(folder_path="data"):
    """
    Belirtilen klasördeki görselleri dosya adına göre okur.

    Args:
        folder_path (str): Görsellerin bulunduğu klasör yolu.

    Returns:
        list of tuple: (dosya_adi, cv2_gorsel_objesi) listesi döner.
    """
    images = []

    if not os.path.exists(folder_path):
        print(f"[HATA] '{folder_path}' klasoru bulunamadi!")
        return images

    filenames = sorted(os.listdir(folder_path))

    for filename in filenames:
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):
            img_path = os.path.join(folder_path, filename)
            img = cv2.imread(img_path)

            if img is not None:
                images.append((filename, img))
            else:
                print(f"[UYARI] {filename} okunamadi!")

    print(f"[BİLGİ] Toplam {len(images)} adet gorsel basariyla yuklendi.")
    return images


if __name__ == "__main__":
    loaded = load_images_from_folder("data")
    if loaded:
        print(
            f"İlk yuklenen gorsel: {loaded[0][0]}, Boyut: {loaded[0][1].shape}"
        )