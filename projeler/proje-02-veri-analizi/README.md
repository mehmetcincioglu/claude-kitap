# Proje 2 — Veri Analiz Aracı (Bölüm 12)

Kirli bir satış CSV’sini pandas ile temizler ve özetler.

- `analiz.py` — temizleme (`temizle`) ve özetleme (`ozetle`) fonksiyonları
- `satis.csv` — örnek veri (bilerek eksik, tekrarlı ve tutarsız satırlar içerir)
- `test_analiz.py` — testler

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python analiz.py
pytest
```

> Kitaptaki Claude API ile yönetici özeti kısmı (`rapor.py`) bu klasörde yoktur; o kod kitapta anlatılır ve API anahtarı gerektirir. Anahtarı asla depoya koymayın.
