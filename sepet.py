from dataclasses import dataclass

@dataclass
class Urun:
    ad: str
    fiyat: float

def sepet_toplami(urunler):
    toplam = sum(u.fiyat for u in urunler)
    return toplam
