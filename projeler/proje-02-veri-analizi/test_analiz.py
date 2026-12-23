import pandas as pd
from analiz import temizle


def ornek():
    return pd.DataFrame({
        "tarih": pd.to_datetime(["2026-01-05"] * 4),
        "sehir": ["istanbul", "İstanbul", "Ankara", "Ankara"],
        "urun": ["Kalem", "Kalem", "Defter", "Defter"],
        "adet": [10, 10, None, 5],
        "fiyat": [12.5, 12.5, 30, 30],
    })


def test_sehir_birlesir():
    assert set(temizle(ornek())["sehir"]) == {"İstanbul", "Ankara"}


def test_eksik_ve_tekrar_atilir():
    assert len(temizle(ornek())) == 2


def test_ciro():
    assert temizle(ornek())["ciro"].sum() == 125 + 150
