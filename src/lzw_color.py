import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import src.lzw_text_sayisal as lzw
from PIL import Image

def renkli_goruntu_ac(dosya_yolu):
    """Renkleri sıkıştırabilmek için, renkli görüntüyü RGB (Kırmızı, Yeşil, Mavi) kanallarına ayırmanız gerekecek.
    PIL kütüphanesini kullanarak, renkli görüntüyü açın ve her bir renk kanalını ayrı bir dizi olarak elde edin."""
    try:
        resim = Image.open(dosya_yolu).convert("RGB")
        return resim
    except FileNotFoundError:
        print(f"Hata: {dosya_yolu} dosyası bulunamadı.")
        return None

def renk_kanallarini_ayir(resim):
    """Renk kanallarını ayırır."""
    if resim:
        kirmizi, yesil, mavi = resim.split()
        return kirmizi, yesil, mavi
    else:
        return None, None, None

def piksel_degerlerini_al(kanal):
    """Renk kanalının piksel değerlerini alır."""
    if kanal:
        piksel_degerleri = list(kanal.getdata())
        return piksel_degerleri
    else:
        return None

def main():
    dosya_yolu = "data/color/color_image.png"  # Renkli test görüntüsünün yolu
    resim = renkli_goruntu_ac(dosya_yolu)
    kirmizi, yesil, mavi = renk_kanallarini_ayir(resim)
    kirmizi_piksel = piksel_degerlerini_al(kirmizi)
    yesil_piksel = piksel_degerlerini_al(yesil)
    mavi_piksel = piksel_degerlerini_al(mavi)

    if kirmizi_piksel and yesil_piksel and mavi_piksel:
        print("Renk kanalları başarıyla ayrıldı ve piksel değerleri alındı.")

        # Renk kanallarını sıkıştır
        kirmizi_kodlanmis = lzw.lzw_kodla(kirmizi_piksel)
        yesil_kodlanmis = lzw.lzw_kodla(yesil_piksel)
        mavi_kodlanmis = lzw.lzw_kodla(mavi_piksel)

        # Sıkıştırılmış kanalları birleştir
        sikistirilmis_veri = [kirmizi_kodlanmis, yesil_kodlanmis, mavi_kodlanmis]

        # Sıkıştırılmış veriyi aç
        kirmizi_cozulmus = lzw.lzw_coz(kirmizi_kodlanmis)
        yesil_cozulmus = lzw.lzw_coz(yesil_kodlanmis)
        mavi_cozulmus = lzw.lzw_coz(mavi_kodlanmis)

        # Renk kanallarını birleştir ve görüntüyü oluştur
        cozulmus_resim = Image.merge("RGB", (Image.frombytes("L", resim.size, bytes(kirmizi_cozulmus)),
                                             Image.frombytes("L", resim.size, bytes(yesil_cozulmus)),
                                             Image.frombytes("L", resim.size, bytes(mavi_cozulmus))))

        cozulmus_resim.save("data/color/color_image_cozulmus.png")
        print("Renkli görüntü sıkıştırma ve açma işlemi tamamlandı.")

    else:
        print("Renk kanalları ayrılırken bir hata oluştu.")

if __name__ == "__main__":
    main()