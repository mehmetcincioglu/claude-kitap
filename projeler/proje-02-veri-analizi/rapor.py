import json
import re

import pandas as pd
from anthropic import Anthropic
from dotenv import load_dotenv

from analiz import temizle, ozetle

load_dotenv()
MODEL = "claude-sonnet-5-6"  # güncel adı kontrol edin

SISTEM = (
    "Sen bir iş analistisin. Yalnızca verilen sayıları "
    "kullan; yeni sayı, yüzde veya tahmin üretme. Türkçe "
    "yaz; en fazla 120 kelime; üç başlık: Özet, Dikkat "
    "çeken, Öneri. Sayıları verildiği gibi yaz."
)


def yonetici_ozeti(ozet):
    client = Anthropic()   # anahtarı ortamdan okur
    veri = json.dumps(ozet, ensure_ascii=False)
    mesaj = client.messages.create(
        model=MODEL, max_tokens=800, system=SISTEM,
        messages=[{"role": "user",
                   "content": f"<veri>{veri}</veri>"}],
    )
    return "".join(b.text for b in mesaj.content
                   if b.type == "text")


def sayilar(metin):
    return set(re.findall(r"\d+(?:\.\d+)?", metin))


def kontrol(ozet, metin):
    izinli = sayilar(json.dumps(ozet))
    return sorted(sayilar(metin) - izinli)


if __name__ == "__main__":
    ham = pd.read_csv("satis.csv", parse_dates=["tarih"])
    temiz = temizle(ham)
    ozet = ozetle(temiz)
    metin = yonetici_ozeti(ozet)
    fazla = kontrol(ozet, metin)
    baslik = f"# Satış özeti ({len(temiz)}/{len(ham)} satır)"
    uyari = f"\n\n> Doğrulanamayan sayılar: {fazla}" if fazla else ""
    open("rapor.md", "w", encoding="utf-8").write(
        baslik + "\n\n" + metin + uyari)
