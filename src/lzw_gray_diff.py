import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import src.lzw_text_sayisal as lzw
from PIL import Image

# ... (Görüntü okuma, fark alma, LZW sıkıştırma/açma, görüntü oluşturma fonksiyonları) ...

def main():
    dosya_yolu1 = "data/gray/image1.png"  # İlk test görüntüsünün yolu
    dosya_yolu2 = "data/gray/image2.png"  # İkinci test görüntüsünün yolu
    cikti_dosyasi = "data/gray/diff_image_cozulmus.png"

    # ... (Görüntüleri okuma, farklarını alma, sıkıştırma, açma, görüntü oluşturma işlemleri) ...

    print("Gri seviye görüntü farkı sıkıştırma ve açma işlemi tamamlandı.")

if __name__ == "__main__":
    main()