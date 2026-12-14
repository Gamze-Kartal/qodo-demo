def sepet_ortalamasi(urunler):
    toplam = sum(u.fiyat for u in urunler)
    return toplam / len(urunler)
