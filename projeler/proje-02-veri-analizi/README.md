# Proje 2 — Veri Analiz Aracı (Bölüm 12)

Kirli bir satış CSV’sini pandas ile temizler, özetler ve Claude API ile yönetici özeti yazdırır.

- `analiz.py` — temizleme (`temizle`) ve özetleme (`ozetle`) fonksiyonları
- `rapor.py` — özeti Claude API’ye gönderir, metindeki sayıları denetler, `rapor.md` yazar
- `satis.csv` — örnek veri (bilerek eksik, tekrarlı ve tutarsız satırlar içerir)
- `test_analiz.py`, `test_rapor.py` — testler (`rapor.py` testleri gerçek API çağrısı yapmaz)
- `.env.example` — anahtar şablonu (değer yok)

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python analiz.py            # API gerekmez
pytest                      # API gerekmez
cp .env.example .env        # sonra .env içine kendi anahtarınızı yazın
python rapor.py
```

> **Durum:** `analiz.py` ve testleri çalıştırılarak doğrulanmıştır. `rapor.py` içindeki API çağrısı gerçek bir anahtarla **denenmemiştir**; yalnızca sahte istemciyle test edilmiştir. Model adını (`MODEL`) Anthropic belgesinden kontrol edin.
> `.env` dosyasını asla depoya eklemeyin (`.gitignore` bunu zaten dışlar).
