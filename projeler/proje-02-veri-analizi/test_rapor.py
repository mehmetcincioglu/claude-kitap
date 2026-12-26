"""rapor.py için testler. Gerçek API çağrısı YAPMAZ: anthropic ve dotenv sahte modüllerle değiştirilir."""
import sys
import types
from pathlib import Path

import pandas as pd

sahte = types.ModuleType("anthropic")
sahte.Anthropic = object
sys.modules.setdefault("anthropic", sahte)
dot = types.ModuleType("dotenv")
dot.load_dotenv = lambda *a, **k: None
sys.modules.setdefault("dotenv", dot)

import rapor  # noqa: E402
from analiz import temizle, ozetle  # noqa: E402

SATIS_DOSYASI = Path(__file__).with_name("satis.csv")


def ozet_ornegi():
    ham = pd.read_csv(SATIS_DOSYASI, parse_dates=["tarih"])
    return ozetle(temizle(ham))


def test_gecerli_sayilar_uyari_vermez():
    o = ozet_ornegi()
    metin = f"Toplam ciro {o['toplam']}."
    assert rapor.kontrol(o, metin) == []


def test_uydurma_sayi_yakalanir():
    o = ozet_ornegi()
    assert rapor.kontrol(o, "İstanbul'un payı yüzde 56") == ["56"]


def test_yonetici_ozeti_metin_birlestirir(monkeypatch):
    class B:  # sahte içerik bloğu
        def __init__(self, t, ty="text"): self.text, self.type = t, ty

    class Msg:
        content = [B("Özet: "), B("x", "tool_use"), B("tamam")]

    class Client:
        class messages:
            @staticmethod
            def create(**kw):
                assert kw["model"] == rapor.MODEL and "<veri>" in kw["messages"][0]["content"]
                return Msg()

    monkeypatch.setattr(rapor, "Anthropic", Client)
    assert rapor.yonetici_ozeti({"a": 1}) == "Özet: tamam"
