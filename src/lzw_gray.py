import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import src.lzw_text_sayisal as lzw
from PIL import Image
def gri_seviye_oku(dosya_yolu):
    """Gri seviye görüntüyü okur ve piksel değerlerini liste olarak döndürür."""
    try:
        resim = Image.open(dosya_yolu).convert("L")  # Gri seviyeye dönüştür
        piksel_degerleri = list(resim.getdata())
        return piksel_degerleri, resim.size
    except FileNotFoundError:
        print(f"Hata: {dosya_yolu} dosyası bulunamadı.")
        return None, None

def gri_seviye_sikistir(piksel_degerleri):
    """Gri seviye piksel değerlerini LZW ile sıkıştırır."""
    kodlanmis_veri = lzw.lzw_kodla(piksel_degerleri)
    return kodlanmis_veri

def gri_seviye_ac(kodlanmis_veri):
    """LZW ile sıkıştırılmış gri seviye verisini açar."""
    piksel_degerleri = lzw.lzw_coz(kodlanmis_veri)
    return piksel_degerleri

def gri_seviye_olustur(piksel_degerleri, boyut, cikti_dosyasi):
    """Gri seviye piksel değerlerinden görüntüyü oluşturur ve kaydeder."""
    resim = Image.new("L", boyut)
    resim.putdata(piksel_degerleri)
    resim.save(cikti_dosyasi)

def main():
    dosya_yolu = "data/gray/gray_image.png"  # Test görüntüsünün yolu
    cikti_dosyasi = "data/gray/gray_image_cozulmus.png"

    piksel_degerleri, boyut = gri_seviye_oku(dosya_yolu)
    if piksel_degerleri:
        kodlanmis_veri = gri_seviye_sikistir(piksel_degerleri)
        cozulmus_piksel_degerleri = gri_seviye_ac(kodlanmis_veri)
        gri_seviye_olustur(cozulmus_piksel_degerleri, boyut, cikti_dosyasi)
        print("Gri seviye görüntü sıkıştırma ve açma işlemi tamamlandı.")

if __name__ == "__main__":
    main()