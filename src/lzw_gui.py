import numpy as np
import cv2
import tkinter as tk
from tkinter import filedialog, messagebox
import os

# Kaydedilecek klasör
DATA_KLASORU = "data"

if not os.path.exists(DATA_KLASORU):
    os.makedirs(DATA_KLASORU)  # Eğer yoksa oluştur

def compress_image(image_path):
    """Görüntüyü sıkıştır ve 'data/sikistirilmis_resim.png' olarak kaydet."""
    img = cv2.imread(image_path)
    if img is None:
        messagebox.showerror("Hata", "Görüntü yüklenemedi!")
        return
    
    # Görüntüyü LZW ile sıkıştır
    encode_param = [cv2.IMWRITE_PNG_COMPRESSION, 9]  # Maksimum sıkıştırma
    compressed_path = os.path.join(DATA_KLASORU, "sikistirilmis_resim.png")
    
    cv2.imwrite(compressed_path, img, encode_param)

    messagebox.showinfo("Başarılı", f"Resim sıkıştırıldı ve '{compressed_path}' olarak kaydedildi.")

def decompress_image():
    """Sıkıştırılmış PNG dosyasını aç ve 'data/acilmis_resim.png' olarak kaydet."""
    compressed_path = os.path.join(DATA_KLASORU, "sikistirilmis_resim.png")

    if not os.path.exists(compressed_path):
        messagebox.showerror("Hata", "Önce bir resmi sıkıştırmalısınız!")
        return

    decompressed_img = cv2.imread(compressed_path)
    decompressed_path = os.path.join(DATA_KLASORU, "acilmis_resim.png")
    
    cv2.imwrite(decompressed_path, decompressed_img)

    messagebox.showinfo("Başarılı", f"Görüntü açıldı ve '{decompressed_path}' olarak kaydedildi!")

# GUI Arayüzü
pencere = tk.Tk()
pencere.title("LZW Görüntü Sıkıştırma")
pencere.geometry("400x200")

def resim_sec():
    """Kullanıcının bir resim dosyası seçmesini sağlar."""
    dosya_yolu = filedialog.askopenfilename(
        title="Bir resim seçin",
        filetypes=[("Resim Dosyaları", "*.bmp;*.png;*.jpg;*.jpeg")]
    )
    
    if dosya_yolu:
        label_secilen.config(text=f"Seçilen Dosya: {os.path.basename(dosya_yolu)}")
        global orijinal_resim_yolu
        orijinal_resim_yolu = dosya_yolu

def sikistir():
    """Seçili resmi sıkıştır."""
    if 'orijinal_resim_yolu' in globals():
        compress_image(orijinal_resim_yolu)

def ac():
    """Sıkıştırılmış resmi aç."""
    decompress_image()

# Arayüz bileşenleri
tk.Button(pencere, text="Resim Seç", command=resim_sec).pack(pady=10)
label_secilen = tk.Label(pencere, text="Seçilen Dosya: Yok", fg="blue")
label_secilen.pack()

tk.Button(pencere, text="Sıkıştır", command=sikistir).pack(pady=5)
tk.Button(pencere, text="Aç", command=ac).pack(pady=5)

pencere.mainloop()
