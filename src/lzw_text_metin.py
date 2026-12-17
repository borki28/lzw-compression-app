def lzw_kodla(veri):
    """LZW kodlama algoritması (sayısal veriler için)."""
    sozluk = {i: (i,) for i in range(256)}  # 0-255 arası sayısal değerler
    sonraki_kod = 256
    p = (veri[0],)
    kodlanmis_veri = []

    for c in veri[1:]:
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
    """LZW kod çözme algoritması (sayısal veriler için)."""
    sozluk = {i: (i,) for i in range(256)}  # 0-255 arası sayısal değerler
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

    return cozulmus_veri
