def metin_oku(dosya_adi):
    """Verilen dosyadan metni okur."""
    try:
        with open(dosya_adi, 'r', encoding='utf-8') as dosya:
            metin = dosya.read()
            return metin
    except FileNotFoundError:
        print(f"Hata: {dosya_adi} dosyası bulunamadı.")
        return None

def lzw_kodla(metin):
    """LZW kodlama algoritması (metin verileri için)."""
    sozluk = {chr(i): (chr(i),) for i in range(256)}  # ASCII karakterler
    sonraki_kod = 256
    p = (metin[0],)
    kodlanmis_veri = []

    for c in metin[1:]:
        pc = p + (c,)
        if pc in sozluk.values():
            p = pc
        else:
            kodlanmis_veri.append(list(sozluk.keys())[list(sozluk.values()).index(p)])
            sozluk[sonraki_kod] = pc
            sonraki_kod += 1
            p = (c,)

    kodlanmis_veri.append(list(sozluk.keys())[list(sozluk.values()).index(p)])
    return kodlanmis_veri

def lzw_coz(kodlanmis_veri):
    """LZW kod çözme algoritması (metin verileri için)."""
    sozluk = {chr(i): (chr(i),) for i in range(256)}  # ASCII karakterler
    sonraki_kod = 256
    p = (kodlanmis_veri[0],)
    cozulmus_veri = list(p)

    for c in kodlanmis_veri[1:]:
        if c in sozluk:
            giris = sozluk[c]
        elif c == sonraki_kod:
            giris = p + (p[0],)
        else:
            raise ValueError("Geçersiz kodlanmış veri")

        cozulmus_veri.extend(giris)
        sozluk[sonraki_kod] = p + (giris[0],)
        sonraki_kod += 1
        p = giris

    return "".join(cozulmus_veri) # Metni stringe dönüştürür.

# Örnek kullanım
metin = metin_oku("data/text/sample.txt")
if metin:
    kodlanmis_veri = lzw_kodla(metin)
    cozulmus_metin = lzw_coz(kodlanmis_veri)

    print("Orijinal Metin:", metin)
    print("Kodlanmış Veri:", kodlanmis_veri)
    print("Çözülmüş Metin:", cozulmus_metin)

    if metin == cozulmus_metin:
        print("Kodlama ve çözme başarılı!")
    else:
        print("Hata: Kodlama ve çözme başarısız!")